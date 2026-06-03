@echo off
REM Backend Startup Batch Script

echo.
echo ======== AI Study Assistant - Backend Server ========
echo.

REM Get current directory
set "PROJECT_ROOT=%CD%"
set "BACKEND_PATH=%PROJECT_ROOT%\ai_backend"

REM Check if venv exists
if not exist "%PROJECT_ROOT%\venv" (
    echo Error: Virtual environment not found!
    echo Please run setup_backend.bat first
    pause
    exit /b 1
)

REM Activate venv
call venv\Scripts\activate.bat

REM Start Django server
cd /d "%BACKEND_PATH%"

echo.
echo Starting Django development server...
echo Server will be available at: http://localhost:8000
echo Admin panel: http://localhost:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver

pause
