@echo off
cd /d "%~dp0"
title Lazy Summary Studio (Port 8800)

:: หน่วงเวลา 2 วินาทีให้เซิร์ฟเวอร์พร้อมก่อนเปิดหน้าเว็บ Local GitHub
start "" /b cmd /c "timeout /t 2 /nobreak >nul && start "" "http://localhost:8800""

:: รันเซิร์ฟเวอร์ Python พอร์ต 8800
python server.py
pause