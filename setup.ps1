# Auto Setup Script - Mobile Remote Controller

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Mobile Remote Controller - Auto Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$setupDir = "C:\mobile-remote-tools"
$adbUrl = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
$scrcpyUrl = "https://github.com/Genymobile/scrcpy/releases/download/v2.3.1/scrcpy-win64-v2.3.1.zip"

# Tao thu muc
Write-Host "[1/5] Dang tao thu muc..." -ForegroundColor Yellow
if (-not (Test-Path $setupDir)) {
    New-Item -ItemType Directory -Path $setupDir | Out-Null
}

# Tai ADB
Write-Host "[2/5] Dang tai ADB..." -ForegroundColor Yellow
$adbZip = "$setupDir\platform-tools.zip"
if (-not (Test-Path "$setupDir\platform-tools\adb.exe")) {
    Invoke-WebRequest -Uri $adbUrl -OutFile $adbZip
    Expand-Archive -Path $adbZip -DestinationPath $setupDir -Force
    Remove-Item $adbZip
    Write-Host "  OK ADB da duoc cai dat" -ForegroundColor Green
} else {
    Write-Host "  ADB da ton tai" -ForegroundColor Gray
}

# Tai scrcpy
Write-Host "[3/5] Dang tai scrcpy..." -ForegroundColor Yellow
$scrcpyZip = "$setupDir\scrcpy.zip"
if (-not (Test-Path "$setupDir\scrcpy-win64-v2.3.1\scrcpy.exe")) {
    Invoke-WebRequest -Uri $scrcpyUrl -OutFile $scrcpyZip
    Expand-Archive -Path $scrcpyZip -DestinationPath $setupDir -Force
    Remove-Item $scrcpyZip
    Write-Host "  OK scrcpy da duoc cai dat" -ForegroundColor Green
} else {
    Write-Host "  scrcpy da ton tai" -ForegroundColor Gray
}

# Them vao PATH
Write-Host "[4/5] Dang cau hinh PATH..." -ForegroundColor Yellow
$currentPath = [Environment]::GetEnvironmentVariable("Path", "User")
$adbPath = "$setupDir\platform-tools"
$scrcpyPath = "$setupDir\scrcpy-win64-v2.3.1"

if ($currentPath -notlike "*$adbPath*") {
    $newPath = $currentPath + ";" + $adbPath
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "  OK Da them ADB vao PATH" -ForegroundColor Green
}

$currentPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($currentPath -notlike "*$scrcpyPath*") {
    $newPath = $currentPath + ";" + $scrcpyPath
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "  OK Da them scrcpy vao PATH" -ForegroundColor Green
}

# Cap nhat PATH
$env:Path = [Environment]::GetEnvironmentVariable("Path", "User") + ";" + $adbPath + ";" + $scrcpyPath

# Kiem tra
Write-Host "[5/5] Kiem tra cai dat..." -ForegroundColor Yellow

$adbExe = "$adbPath\adb.exe"
$scrcpyExe = "$scrcpyPath\scrcpy.exe"

if (Test-Path $adbExe) {
    & $adbExe version | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  OK ADB hoat dong" -ForegroundColor Green
    }
}

if (Test-Path $scrcpyExe) {
    & $scrcpyExe --version | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  OK scrcpy hoat dong" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "CAI DAT HOAN TAT!" -ForegroundColor Green
Write-Host ""
Write-Host "Buoc tiep theo:" -ForegroundColor Cyan
Write-Host "1. Cam dien thoai vao USB"
Write-Host "2. Bat USB Debugging"
Write-Host "3. Chay: python backend/main.py"
Write-Host "4. Mo: http://localhost:8000"
