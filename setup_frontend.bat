@echo off
REM Frontend Setup Batch Script

echo.
echo ======== AI Study Assistant - Frontend Setup ========
echo.

REM Get current directory and navigate to frontend
set "PROJECT_ROOT=%CD%"
set "FRONTEND_PATH=%PROJECT_ROOT%\frontend"

cd /d "%FRONTEND_PATH%"

echo [1/2] Installing npm dependencies...
call npm install

echo.
echo [2/2] Checking Angular CLI...
npm list -g @angular/cli >nul 2>&1
if errorlevel 1 (
    echo Installing Angular CLI globally...
    call npm install -g @angular/cli
) else (
    echo Angular CLI already installed
)

echo.
echo ✓ Frontend setup complete!
echo.
echo To start the frontend server, run:
echo   npm start
echo   or
echo   ng serve --open
echo.
pause
