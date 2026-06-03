@echo off
REM Backend Setup Batch Script for Windows Command Prompt
REM This script sets up the Django backend

echo.
echo ======== AI Study Assistant - Backend Setup ========
echo.

REM Get current directory
set "PROJECT_ROOT=%CD%"
set "BACKEND_PATH=%PROJECT_ROOT%\ai_backend"

REM Step 1: Create virtual environment
echo [1/4] Creating Python virtual environment...
if not exist "%PROJECT_ROOT%\venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

REM Step 2: Activate virtual environment
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

REM Step 3: Install dependencies
echo [3/4] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

REM Step 4: Run migrations
echo [4/4] Running migrations...
cd /d "%BACKEND_PATH%"
python manage.py migrate

echo.
echo ✓ Backend setup complete!
echo.
echo To start the backend server, run:
echo   python manage.py runserver
echo.
pause
