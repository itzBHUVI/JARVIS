
@echo off
title JARVIS Launcher

cd /d "%~dp0"

echo ============================
echo       STARTING JARVIS
echo ============================

if not exist "%~dp0.venv\Scripts\python.exe" (
    echo ERROR: Python virtual environment not found.
    pause
    exit /b 1
)

if not exist "%~dp0server.py" (
    echo ERROR: server.py not found.
    pause
    exit /b 1
)

start "JARVIS Backend" /min "%~dp0.venv\Scripts\python.exe" "%~dp0server.py"

timeout /t 5 /nobreak >nul

start "" msedge http://localhost:8000

exit
