@echo off
setlocal
echo.
echo ==================================================
echo PII Anonymizer - Kutuphane Indirme (Hazirlik)
echo ==================================================
echo.
echo Bu islem internet gerektirir. Gerekli dosyalar (wheels)
echo klasorune indirilecek.
echo.

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

pip download -r requirements.txt -d wheels

echo.
echo [✓] Indirme tamamlandi! Tum '.whl' dosyalari 'wheels' klasorunde.
echo Artik bu proje klasorunu internetsiz makineye tasiyabilirsiniz.
echo.
pause
