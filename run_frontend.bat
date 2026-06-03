@echo off
REM Frontend Startup Batch Script

echo.
echo ======== AI Study Assistant - Frontend Server ========
echo.

REM Get current directory and navigate to frontend
set "PROJECT_ROOT=%CD%"
set "FRONTEND_PATH=%PROJECT_ROOT%\frontend"

cd /d "%FRONTEND_PATH%"

REM Check if node_modules exists
if not exist "%FRONTEND_PATH%\node_modules" (
    echo Error: Dependencies not found!
    echo Please run setup_frontend.bat first
    pause
    exit /b 1
)

echo.
echo Starting Angular development server...
echo Frontend will be available at: http://localhost:4200
echo.
echo Press Ctrl+C to stop the server
echo.

call ng serve --open

pause
