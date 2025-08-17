@echo off
chcp 65001 >nul

:: Check if virtual environment exists
if not exist venv (
    echo [*] Creating virtual environment...
    python -m venv venv
)

:: Install dependencies
echo [*] Installing dependencies...
venv\Scripts\pip install -r requirements.txt >nul

:: Ask for YouTube URL
set /p URL=Enter YouTube link: 

:: Run downloader.py inside venv
venv\Scripts\python.exe downloader.py "%URL%"

pause
