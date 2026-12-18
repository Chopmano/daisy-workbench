@echo off
title Daisy Local Web Studio (PJXX - Port 88XX)
cd /d "%~dp0"

echo ===========================================================
echo Starting Daisy Local Web Studio (Port 88XX)...
echo URL: http://localhost:88XX/
echo ===========================================================

if not "%LAZY_NO_BROWSER%"=="1" start "" http://localhost:88XX/

python server_base.py

if not "%LAZY_MANAGED%"=="1" if %errorlevel% neq 0 pause
