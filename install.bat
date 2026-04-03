@echo off
setlocal
echo.
echo ================================================
echo PII Anonymizer - Kurulum (TAMAMEN OFFLINE)
echo ================================================

where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] Python bulunamadi. Lutfen kurun.
    pause
    exit /b 1
)

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

dir /b wheels\*.whl >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] HATA: 'wheels' klasorunde kurulum dosyasi bulunamadi!
    echo Lutfen once interneti olan bir bilgisayarda 'download_wheels.bat'
    echo dosyasini calistirarak paketleri indirin.
    pause
    exit /b 1
)

if not exist "venv" (
    echo [*] Sanal ortam venv olusturuluyor...
    python -m venv venv
)

echo [*] Sanal ortam aktif ediliyor...
call venv\Scripts\activate

echo [*] Paketler sadece yerel wheels klasorunden kuruluyor...
pip install --no-index --find-links="wheels" -r requirements.txt --quiet

echo [✓] Kurulum tamamlandi!
echo.
echo Baslatmak icin: run.bat dosyasini kullanin.
echo.
pause
