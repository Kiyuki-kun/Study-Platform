# Complete Project Setup - All in One
# This script sets up both backend and frontend for the AI Study Assistant

Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     AI STUDY ASSISTANT - COMPLETE SETUP & RUN SCRIPT          ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan

$projectRoot = $PSScriptRoot
$backendPath = "$projectRoot\ai_backend"
$frontendPath = "$projectRoot\frontend"

# Color functions
function Write-Success { Write-Host $args -ForegroundColor Green }
function Write-Info { Write-Host $args -ForegroundColor Cyan }
function Write-Error { Write-Host $args -ForegroundColor Red }
function Write-Warn { Write-Host $args -ForegroundColor Yellow }

# ============================================================================
# STEP 1: CREATE MYSQL DATABASE
# ============================================================================
Write-Host "`n" 
Write-Info "════ STEP 1: Database Setup ════"
try {
    Write-Info "Creating MySQL database..."
    mysql -u root -e "CREATE DATABASE IF NOT EXISTS ai_study_assistant;" 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Success "✓ Database created successfully"
    } else {
        Write-Warn "⚠ Could not verify database (MySQL might not be running)"
        Write-Info "Make sure MySQL is running. Continue? (Y/n)"
        $choice = Read-Host
        if ($choice.ToLower() -eq 'n') { exit 1 }
    }
} catch {
    Write-Warn "⚠ Database setup skipped (MySQL not available)"
}

# ============================================================================
# STEP 2: BACKEND SETUP
# ============================================================================
Write-Host "`n"
Write-Info "════ STEP 2: Backend Setup ════"

# Create virtual environment
if (-Not (Test-Path "$projectRoot\venv")) {
    Write-Info "Creating Python virtual environment..."
    python -m venv "$projectRoot\venv"
    Write-Success "✓ Virtual environment created"
} else {
    Write-Success "✓ Virtual environment already exists"
}

# Activate venv
Write-Info "Activating virtual environment..."
& "$projectRoot\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -eq 0) {
    Write-Success "✓ Virtual environment activated"
}

# Install dependencies
Write-Info "Installing backend dependencies..."
pip install --upgrade pip 2>&1 | Out-Null
pip install -r "$projectRoot\requirements.txt"
Write-Success "✓ Backend dependencies installed"

# Run migrations
Write-Info "Running database migrations..."
Set-Location $backendPath
python manage.py migrate
if ($LASTEXITCODE -eq 0) {
    Write-Success "✓ Database migrations completed"
} else {
    Write-Error "✗ Migration failed - check MySQL connection"
}

# Create admin user
Write-Info "`nCreating admin user..."
Write-Warn "Enter admin username (default: admin):"
$username = Read-Host
if ([string]::IsNullOrWhiteSpace($username)) { $username = "admin" }

Write-Warn "Enter admin email (default: admin@example.com):"
$email = Read-Host
if ([string]::IsNullOrWhiteSpace($email)) { $email = "admin@example.com" }

Write-Warn "Enter admin password (default: Admin123!):"
$password = Read-Host -AsSecureString

if ($password.Length -eq 0) { 
    $password = ConvertTo-SecureString "Admin123!" -AsPlainText -Force
}

$plainPassword = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto([System.Runtime.InteropServices.Marshal]::SecureStringToCoTaskMemUnicode($password))

python manage.py shell <<EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='$username').exists():
    User.objects.create_superuser(username='$username', email='$email', password='$plainPassword', role='teacher')
    print("✓ Admin user created")
else:
    print("✓ Admin user already exists")
EOF

Write-Success "✓ Backend setup complete!"
Set-Location $projectRoot

# ============================================================================
# STEP 3: FRONTEND SETUP
# ============================================================================
Write-Host "`n"
Write-Info "════ STEP 3: Frontend Setup ════"

Set-Location $frontendPath

# Check if node_modules exists
if (-Not (Test-Path "$frontendPath\node_modules")) {
    Write-Info "Installing npm dependencies..."
    npm install
    if ($LASTEXITCODE -eq 0) {
        Write-Success "✓ Frontend dependencies installed"
    }
} else {
    Write-Success "✓ Frontend dependencies already installed"
}

# Install Angular CLI globally
Write-Info "Checking Angular CLI..."
ng --version 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Info "Installing Angular CLI globally..."
    npm install -g @angular/cli
    Write-Success "✓ Angular CLI installed"
} else {
    Write-Success "✓ Angular CLI already installed"
}

Write-Success "✓ Frontend setup complete!"

# ============================================================================
# SUMMARY
# ============================================================================
Write-Host "`n"
Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║               ✓ SETUP COMPLETE                               ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Green

Write-Host "`n📝 NEXT STEPS:"
Write-Host "`n1️⃣  START BACKEND (Open a new PowerShell window):"
Write-Host "   cd $projectRoot" -ForegroundColor White
Write-Host "   .\run_backend.ps1" -ForegroundColor White

Write-Host "`n2️⃣  START FRONTEND (Open another new PowerShell window):"
Write-Host "   cd $projectRoot" -ForegroundColor White
Write-Host "   .\run_frontend.ps1" -ForegroundColor White

Write-Host "`n🌐 ACCESS POINTS:"
Write-Host "   Frontend:     http://localhost:4200" -ForegroundColor Cyan
Write-Host "   Backend API:  http://localhost:8000/api" -ForegroundColor Cyan
Write-Host "   Admin Panel:  http://localhost:8000/admin" -ForegroundColor Cyan

Write-Host "`n🔐 LOGIN CREDENTIALS:"
Write-Host "   Username: $username" -ForegroundColor Yellow
Write-Host "   Password: (as entered above)" -ForegroundColor Yellow

Write-Host "`n"
