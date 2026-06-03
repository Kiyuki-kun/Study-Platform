# Frontend Startup Script
Write-Host "=== AI Study Assistant - Frontend Server ===" -ForegroundColor Green

# Navigate to frontend directory
$frontendPath = "$PSScriptRoot\frontend"
Set-Location $frontendPath

# Check if node_modules exists
if (-Not (Test-Path "node_modules")) {
    Write-Host "Dependencies not found! Please run setup_frontend.ps1 first" -ForegroundColor Red
    exit 1
}

Write-Host "`n✓ Starting Angular development server..." -ForegroundColor Cyan
Write-Host "Frontend will be available at: http://localhost:4200" -ForegroundColor Yellow
Write-Host "`nPress Ctrl+C to stop the server" -ForegroundColor Yellow

ng serve --open
