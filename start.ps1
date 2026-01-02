# One-click start script
Write-Host "=== Mobile Remote Controller - Quick Start ===" -ForegroundColor Cyan
Write-Host ""

# Check device first
& "$PSScriptRoot\check-device.ps1"

if ($LASTEXITCODE -eq 0) {
    Write-Host "Dang khoi dong server..." -ForegroundColor Yellow
    Write-Host ""
    
    # Reload PATH
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","User") + ";" + [System.Environment]::GetEnvironmentVariable("Path","Machine")
    
    # Start server
    python "$PSScriptRoot\backend\main.py"
} else {
    Write-Host ""
    Write-Host "Vui long lam theo huong dan o tren truoc!" -ForegroundColor Red
}
