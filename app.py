import os
import sys
import signal
import json
import threading
import webbrowser
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Optional

from engine.detectors import detect_in_text, detect_in_json
from engine.anonymizers import anonymize

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = Path.home() / "PII_Anonymizer_Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PORT = 8000

app = FastAPI(title="PII Anonymizer", docs_url=None, redoc_url=None)

class AnonymizeRequest(BaseModel):
    content: str
    format: str = "text"
    method: str = "mask"
    token_map: Optional[dict] = None
    filename: Optional[str] = "input"

class DetectRequest(BaseModel):
    content: str
    format: str = "text"

@app.get("/", response_class=HTMLResponse)
async def root():
    return FileResponse(STATIC_DIR / "index.html")

@app.post("/detect")
async def detect_pii(req: DetectRequest):
    if req.format == "json":
        try:
            data = json.loads(req.content)
            matches = detect_in_json(data)
        except:
            matches = detect_in_text(req.content)
    else:
        matches = detect_in_text(req.content)
    
    summary = {}
    for m in matches:
        summary[m.label] = summary.get(m.label, 0) + 1
    return {
        "matches": [{"type": m.type, "value": m.value, "start": m.start, "end": m.end, "label": m.label} for m in matches],
        "summary": summary
    }

@app.post("/anonymize")
async def do_anonymize(req: AnonymizeRequest):
    if req.format == "json":
        try:
            data = json.loads(req.content)
            matches = detect_in_json(data)
        except:
            matches = detect_in_text(req.content)
    else:
        matches = detect_in_text(req.content)

    result = anonymize(req.content, matches, req.method, req.token_map)
    
    stem = req.filename.split('.')[0]
    out_path = OUTPUT_DIR / f"{stem}_anonymized.txt"
    out_path.write_text(result["anonymized"], encoding="utf-8")

    if result.get("token_map"):
        map_path = OUTPUT_DIR / f"{stem}_token_map.json"
        map_path.write_text(json.dumps(result["token_map"], ensure_ascii=False, indent=2), encoding="utf-8")

    report_path = OUTPUT_DIR / f"{stem}_report.json"
    report_path.write_text(json.dumps(result["report"], ensure_ascii=False, indent=2), encoding="utf-8")

    summary = {}
    for m in matches:
        summary[m.label] = summary.get(m.label, 0) + 1

    return {
        "anonymized": result["anonymized"],
        "report": result["report"],
        "token_map": result.get("token_map"),
        "total": len(matches),
        "summary": summary,
        "saved_to": str(out_path),
    }

@app.post("/shutdown")
async def shutdown():
    def _stop():
        os.kill(os.getpid(), signal.SIGTERM)
    threading.Timer(0.8, _stop).start()
    return {"ok": True}

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

if __name__ == "__main__":
    url = f"http://localhost:{PORT}"
    print(f"\n🔒 PII Anonymizer başlatılıyor...")
    print(f"📂 Çıktı dizini: {OUTPUT_DIR}")
    print(f"🌐 Adres: {url}")
    print("   (Firefox önerilir)\n")
    print("   Durdurmak için: Ctrl+C...")
    
    def open_browser():
        webbrowser.open(url)
    threading.Timer(1.5, open_browser).start()
    
    uvicorn.run(app, host="127.0.0.1", port=PORT, log_level="warning")
