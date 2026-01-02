# Auto-check device connection and guide user
Write-Host "=== Mobile Remote Controller - Device Check ===" -ForegroundColor Cyan
Write-Host ""

$adbPath = "C:\mobile-remote-tools\platform-tools\adb.exe"

# Check if ADB exists
if (-not (Test-Path $adbPath)) {
    Write-Host "[ERROR] Chua cai dat ADB!" -ForegroundColor Red
    Write-Host "Chay: .\setup.ps1" -ForegroundColor Yellow
    exit 1
}

# Check devices
Write-Host "Dang tim thiet bi..." -ForegroundColor Yellow
$devices = & $adbPath devices

if ($devices -match "unauthorized") {
    Write-Host ""
    Write-Host "[WARNING] THIET BI CHUA CHO PHEP KET NOI!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Tren dien thoai cua ban:" -ForegroundColor Cyan
    Write-Host "  1. Se hien popup: 'Allow USB debugging?'" -ForegroundColor White
    Write-Host "  2. Tich vao: 'Always allow from this computer'" -ForegroundColor Green
    Write-Host "  3. Nhan: 'OK'" -ForegroundColor Green
    Write-Host ""
    Write-Host "Sau do chay lai script nay!" -ForegroundColor Yellow
    exit 1
}

if ($devices -match "\s+device\s*$") {
    $deviceId = ($devices -split "`n" | Where-Object { $_ -match "device$" } | Select-Object -First 1).Split()[0]
    Write-Host ""
    Write-Host "[SUCCESS] DA KET NOI THANH CONG!" -ForegroundColor Green
    Write-Host "Device ID: $deviceId" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Bay gio ban co the:" -ForegroundColor Yellow
    Write-Host "  1. Chay: python backend/main.py" -ForegroundColor White
    Write-Host "  2. Mo trinh duyet: http://localhost:8000" -ForegroundColor White
    Write-Host "  3. Nhan 'Ket noi dien thoai' -> 'Bat man hinh'" -ForegroundColor White
    Write-Host ""
    Write-Host "Lan sau chi can cam day la dung duoc ngay!" -ForegroundColor Green
    exit 0
}

# No device found
Write-Host ""
Write-Host "[ERROR] KHONG TIM THAY THIET BI!" -ForegroundColor Red
Write-Host ""
Write-Host "Huong dan kich hoat (CHI LAM 1 LAN):" -ForegroundColor Cyan
Write-Host ""
Write-Host "Tren Android:" -ForegroundColor Yellow
Write-Host "  1. Cai dat -> Ve dien thoai" -ForegroundColor White
Write-Host "  2. Nhan 7 lan vao 'So ban dung' (Build number)" -ForegroundColor White
Write-Host "     -> Se hien: 'You are now a developer!'" -ForegroundColor Green
Write-Host ""
Write-Host "  3. Quay lai -> Tuy chon nha phat trien (Developer options)" -ForegroundColor White
Write-Host "  4. Bat 'USB Debugging' = ON" -ForegroundColor Green
Write-Host ""
Write-Host "  5. Cam day USB vao may tinh" -ForegroundColor White
Write-Host "  6. Tren dien thoai chon 'Transfer files' (MTP)" -ForegroundColor White
Write-Host "  7. Cho phep popup 'Allow USB debugging?'" -ForegroundColor Green
Write-Host ""
Write-Host "Sau do chay lai: .\check-device.ps1" -ForegroundColor Yellow
Write-Host ""
Write-Host "Xem huong dan chi tiet: USB_DEBUGGING_GUIDE.md" -ForegroundColor Cyan
Write-Host ""

