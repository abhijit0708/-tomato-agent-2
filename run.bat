@echo off
title Agri Super Agent

cd /d "%~dp0"

echo ========================================
echo    Agricultural Super AI Agent
echo ========================================

if not exist "venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Installing dependencies...

venv\Scripts\python.exe -m pip install -r requirements.txt

if errorlevel 1 (
    echo Installation failed!
    pause
    exit /b 1
)

echo.
echo Starting Agricultural Super AI Agent...
echo.

venv\Scripts\python.exe -m streamlit run app.py --server.port 8501

pause