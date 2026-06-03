# Frontend Setup Script
Write-Host "=== AI Study Assistant - Frontend Setup ===" -ForegroundColor Green

# Navigate to frontend directory
$frontendPath = "$PSScriptRoot\frontend"
Set-Location $frontendPath

Write-Host "`n[1/2] Installing frontend dependencies..." -ForegroundColor Cyan
npm install

Write-Host "`n[2/2] Installing Angular CLI globally..." -ForegroundColor Cyan
npm install -g @angular/cli

Write-Host "`n✓ Frontend setup complete!" -ForegroundColor Green
Write-Host "`nTo start the frontend server, run: npm start" -ForegroundColor Cyan
Write-Host "Or use: ng serve --open" -ForegroundColor Cyan
