# Backend Startup Script
Write-Host "=== AI Study Assistant - Backend Server ===" -ForegroundColor Green

cd $PSScriptRoot

# Check if virtual environment exists
if (-Not (Test-Path "venv")) {
    Write-Host "Virtual environment not found! Please run setup_backend.ps1 first" -ForegroundColor Red
    exit 1
}

# Activate virtual environment
& .\venv\Scripts\Activate.ps1

# Navigate to Django project
cd ai_backend

# Start server
Write-Host "`n✓ Starting Django development server..." -ForegroundColor Cyan
Write-Host "Server will be available at: http://localhost:8000" -ForegroundColor Yellow
Write-Host "Admin panel: http://localhost:8000/admin/" -ForegroundColor Yellow
Write-Host "`nPress Ctrl+C to stop the server" -ForegroundColor Yellow

python manage.py runserver
