# Backend Setup Script
Write-Host "=== AI Study Assistant - Backend Setup ===" -ForegroundColor Green

# Step 1: Navigate to project
Write-Host "`n[1/4] Setting up environment..." -ForegroundColor Cyan
cd $PSScriptRoot

# Step 2: Create virtual environment if it doesn't exist
if (-Not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
} else {
    Write-Host "Virtual environment already exists" -ForegroundColor Green
}

# Step 3: Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Step 4: Install dependencies
Write-Host "`n[2/4] Installing dependencies..." -ForegroundColor Cyan
pip install --upgrade pip
pip install -r requirements.txt

# Step 5: Run migrations
Write-Host "`n[3/4] Running database migrations..." -ForegroundColor Cyan
cd ai_backend
python manage.py migrate

# Step 6: Create superuser if needed
Write-Host "`n[4/4] Creating admin user..." -ForegroundColor Cyan
Write-Host "If prompted, you can create an admin account (or press Ctrl+C to skip)" -ForegroundColor Yellow

Write-Host "`n✓ Backend setup complete!" -ForegroundColor Green
Write-Host "`nTo start the backend server, run: python manage.py runserver" -ForegroundColor Cyan
