# Mobile Remote Controller

Điều khiển điện thoại Android từ xa qua web browser.

## 🚀 Chạy nhanh (Development)

### 1. Cài đặt dependencies

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**System (cần scrcpy + ADB):**
- Windows: `choco install scrcpy adb`
- Linux: `sudo apt install scrcpy adb`
- macOS: `brew install scrcpy android-platform-tools`

### 2. Kết nối Android

```bash
# Bật USB debugging trên Android
# Settings → Developer Options → USB Debugging

# Kết nối USB hoặc WiFi
adb devices

# WiFi ADB (optional):
# adb tcpip 5555
# adb connect <IP-ĐIỆN-THOẠI>:5555
```

### 3. Chạy server

```bash
cd backend
python main.py
```

Mở browser: `http://localhost:8000`

## 🐳 Chạy với Docker

```bash
# Build và chạy
docker-compose up -d

# Xem logs
docker-compose logs -f

# Dừng
docker-compose down
```

## 📱 Cài đặt PWA trên mobile

1. Mở `http://<IP-SERVER>:8000` trên browser Android
2. Menu → "Add to Home Screen"
3. App sẽ xuất hiện như native app

## 📖 Cách sử dụng

1. Nhấn **Kết nối** để kết nối WebSocket
2. Nhấn **Thiết bị** để xem danh sách Android đã kết nối
3. Nhấn **Bật màn hình** để khởi động screen mirroring
4. Click/vuốt trên canvas để điều khiển điện thoại

## 🎮 Điều khiển

- **Click chuột** → Tap trên màn hình
- **Kéo chuột** → Swipe/scroll
- **Bàn phím:**
  - `Backspace` → Xóa
  - `Enter` → Enter
  - `Esc` → Back button
  - `Home` → Home button

## 📁 Cấu trúc

```
mobile_remote_controller/
├── backend/
│   ├── main.py              # FastAPI server
│   └── requirements.txt
├── web/                     # Frontend
│   ├── index.html
│   ├── app.js
│   ├── style.css
│   ├── manifest.json        # PWA
│   └── service-worker.js
├── Dockerfile
└── docker-compose.yml
```

## ⚠️ Lưu ý

- Android phải bật USB Debugging
- scrcpy chỉ hỗ trợ Android (không hỗ trợ iOS)
- Độ trễ phụ thuộc vào WiFi/USB connection
- Game real-time PvP có thể bị lag

## 🚢 Deploy lên Cloud

**Railway:**
```bash
railway login
railway init
railway up
```

**Render/Fly.io:** Tương tự, chỉ cần push Dockerfile

## 📄 License

MIT
