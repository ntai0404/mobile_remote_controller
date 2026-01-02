# Tech Stack - Mobile Remote Controller

## Đánh giá độ khả thi: **8.5/10** ✅

## Kiến trúc tổng quan

```
┌─────────────────┐         WiFi          ┌──────────────────┐
│   Web Client    │ ◄─────────────────► │  Python Backend  │
│  (HTML/JS/CSS)  │   WebSocket/HTTP    │   (FastAPI)      │
└─────────────────┘                       └──────────────────┘
                                                    │
                                                    │ ADB/scrcpy
                                                    ▼
                                          ┌──────────────────┐
                                          │  Android Device  │
                                          │  (via USB/WiFi)  │
                                          └──────────────────┘
```

## Tech Stack Chi tiết

### 🎯 Backend - Python
**Framework:** FastAPI
- ✅ **Lý do chọn:** Nhanh, async, WebSocket built-in, auto docs
- ✅ **Deploy:** Uvicorn (dev) → Docker (production)
- ✅ **Cross-platform:** Windows/Linux/macOS

**Core Libraries:**
```python
fastapi==0.104.1       # Web framework + WebSocket
uvicorn==0.24.0        # ASGI server
python-socketio==5.10  # Alternative to WebSocket (fallback)
opencv-python==4.8     # Image processing (nếu cần compress frame)
```

**Android Control:**
- **scrcpy** (https://github.com/Genymobile/scrcpy)
  - ✅ Mirror màn hình Android qua ADB
  - ✅ Input injection (touch, keyboard)
  - ✅ Low latency (~30-100ms)
  - ✅ Open source, không cần root
  - ⚠️ Yêu cầu: ADB debugging enabled

### 🌐 Frontend - HTML/JS
**Pure Vanilla Stack (No frameworks):**
```
├── index.html          # Single page
├── style.css           # Minimal styling
└── app.js              # WebSocket + Canvas rendering
```

**Core APIs:**
- `WebSocket` - Nhận video frames + gửi touch events
- `<canvas>` - Render màn hình điện thoại
- `MediaStream API` - (Optional) nếu dùng WebRTC thay WebSocket

**Không dùng:**
- ❌ React/Vue/Angular (quá phức tạp)
- ❌ Build tools (Webpack/Vite) - deploy trực tiếp HTML

### 📱 Mobile Access - PWA (Progressive Web App)
**Không cần build APK Android!**

**Cách hoạt động:**
1. User mở browser trên Android → `https://yourapp.com`
2. Bấm menu → "Add to Home Screen"
3. App xuất hiện như native app
4. Mở lại = mở web app (offline-ready)

**Tech:**
- `manifest.json` - Metadata (icon, name, colors)
- `service-worker.js` - Cache & offline support
- Responsive CSS - Fit màn hình mobile

✅ **Ưu điểm:**
- Không cần file APK/AAB
- Không cần Google Play Store
- Update = deploy Docker (instant update)
- Hoạt động cả iOS/Android/Desktop

## Deployment Strategy - Docker All-in-One 🐳

### Kiến trúc đơn giản
```
┌────────────────────────────────┐
│      Docker Container          │
│  ┌──────────┐   ┌───────────┐ │
│  │  Nginx   │──▶│  FastAPI  │ │
│  │ (static) │   │ (backend) │ │
│  └──────────┘   └───────────┘ │
│       │              │         │
│    Port 80        Port 8000    │
└───────┼──────────────┼─────────┘
        │              │
        └──────────────┴─────► Users (Web/Mobile/Desktop)
```

### 📦 Dockerfile
```dockerfile
FROM python:3.11-slim

# Install scrcpy dependencies
RUN apt-get update && apt-get install -y \
    scrcpy adb nginx

# Copy code
WORKDIR /app
COPY backend/ /app/backend/
COPY web/ /usr/share/nginx/html/

# Install Python deps
RUN pip install -r backend/requirements.txt

# Expose ports
EXPOSE 80 8000

# Start services
CMD nginx && uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### 🚀 Deploy Options

**Option 1: Cloud (Railway/Render/Fly.io)**
```bash
# 1 lệnh deploy
docker build -t mobile-controller .
railway up  # hoặc render deploy
```
- ✅ FREE tier có sẵn
- ✅ Auto HTTPS
- ✅ Domain: `your-app.railway.app`

**Option 2: VPS/Local Server**
```bash
docker-compose up -d
```
- ✅ Kiểm soát hoàn toàn
- ✅ No vendor lock-in

### 📱 Mobile Access = PWA
**User Android/iOS:**
1. Mở browser → `https://your-app.railway.app`
2. Menu → "Add to Home Screen"
3. Done! (Không cần APK)

**User Desktop:**
- Truy cập trực tiếp URL
- Hoặc wrap bằng Electron (optional)

### File cần thiết cho PWA
```
web/
├── index.html
├── app.js
├── style.css
├── manifest.json       # PWA metadata
├── service-worker.js   # Offline cache
└── icons/
    ├── icon-192.png
    └── icon-512.png
```

## File Structure

```
mobile_remote_controller/
├── backend/
│   ├── main.py                  # FastAPI server
│   ├── requirements.txt         # Python deps
│   └── utils/
│       ├── scrcpy_manager.py    # Control scrcpy process
│       └── websocket_handler.py # WS logic
│
├── web/                         # PWA Frontend
│   ├── index.html               # UI
│   ├── app.js                   # Client logic
│   ├── style.css                # Minimal CSS
│   ├── manifest.json            # PWA config
│   ├── service-worker.js        # Offline support
│   └── icons/                   # PWA icons
│       ├── icon-192.png
│       └── icon-512.png
│
├── Dockerfile                   # Docker build
├── docker-compose.yml           # Local dev
├── nginx.conf                   # Static file serving
│
└── docs/
    ├── usecase.md
    └── tech_base.md
```

## Workflow Phát triển

### Phase 1: Core (1-2 ngày)
1. ✅ Setup FastAPI backend với WebSocket
2. ✅ HTML client với canvas rendering
3. ✅ Tích hợp scrcpy

### Phase 2: Optimization (2-3 ngày)
4. ⚙️ Compress video frames (JPEG/WebP)
5. ⚙️ Input lag optimization
6. 🐳 Tạo Dockerfile + docker-compose
8. 🌐 Deploy lên Railway/Render
9. 📱 Thêm manifest.json + service-worker (PWA)
7. 🌐 Deploy web lên Vercel + Railway
8. 💻 (Optional) Build desktop với Electron
9. 📱 (Optional) Build mobile với Capacitor

## Ưu điểm Stack này

✅ **Tối giản:**
- Backend: 1 file Python (~200 lines)
- Frontend: 3 files (~300 lines total)

✅ **Dễ deploy:**
- Docker: 1 lệnh `docker build` + `railway up`
- PWA: User tự cài từ browser (không cần APK)
- Update: Deploy Docker → tất cả user auto update

✅ **Cross-platform:**
- Same codebase cho mọi nền tảng
- Python chạy trên Windows/Mac/Linux

✅ **Không cần học framework phức tạp:**
- Pure HTML/JS (mọi dev đều biết)
- FastAPI syntax đơn giản như Flask

## Giới hạn cần biết

⚠️ **scrcpy yêu cầu:**
- ADB debugging enabled trên Android
- USB cable hoặc WiFi ADB setup

⚠️ **Performance:**
- WiFi ADB chậm hơn USB (~20% latency)
- Game AAA combat-heavy khó (turn-based OK)

⚠️ **iOS:**
- scrcpy KHÔNG hỗ trợ iOS
- Cần giải pháp khác (libimobiledevice - phức tạp hơn)

## Kết luận

**Đề xuất stack:**
- ✅ Backend: FastAPI + scrcpy
- ✅ Frontend: PWA (HTML/JS/CSS + manifest)
- ✅ Deploy: Docker → Railway/Render (1 container)
- ✅ Mobile: PWA "Add to Home Screen" (không cần APK)

**Độ khả thi:** 8.5/10 cho Android, 4/10 cho iOS
