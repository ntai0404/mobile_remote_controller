"""
Mobile Remote Controller - Backend
Cực kỳ đơn giản, chỉ cần FastAPI + WebSocket
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import subprocess
import asyncio
import json
import os

# Import services
from services import ADBService, InputService, DeviceService

app = FastAPI(title="Mobile Remote Controller")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

scrcpy_process = None

@app.get("/api/health")
async def health():
    return {"status": "ok", "scrcpy_running": scrcpy_process is not None}

@app.get("/api/server-info")
async def server_info():
    """Trả về địa chỉ IP của server để tạo QR code"""
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    return {"ip": local_ip, "port": 8000, "url": f"http://{local_ip}:8000"}

@app.post("/api/generate-pairing-code")
async def generate_pairing_code():
    """Tạo mã 6 số để ghép nối điện thoại qua ADB wireless"""
    import random
    code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    return {"code": code, "expires_in": 300}

@app.post("/api/register-mobile")
async def register_mobile(request: dict):
    """
    Đăng ký thiết bị mobile khi quét QR.
    Tự động kết nối qua ADB wireless nếu có thể.
    """
    import hashlib
    import time
    
    # Tạo device ID từ user agent
    device_id = hashlib.md5(str(request.get('userAgent', '')).encode()).hexdigest()[:8]
    
    # Lưu thông tin thiết bị (nên dùng database thực tế)
    # TODO: Tự động kết nối ADB nếu thiết bị hỗ trợ
    
    return {
        "status": "success",
        "device_id": device_id.upper(),
        "message": "Thiết bị đã được đăng ký"
    }

@app.get("/api/devices")
async def list_devices():
    devices = ADBService.list_devices()
    return {"devices": devices, "count": len(devices)}

@app.post("/api/pair")
async def pair_device(ip: str, port: str, code: str):
    output = ADBService.pair(ip, port, code)
    if "successfully paired" in output.lower():
        return {"status": "success", "message": output}
    return {"status": "error", "message": output}

@app.post("/api/connect-wifi")
async def connect_wifi(ip: str, port: str = "5555"):
    output = ADBService.connect(ip, port)
    if "connected" in output.lower():
        return {"status": "success", "message": output}
    return {"status": "error", "message": output}

@app.get("/api/scan-network")
async def scan_network():
    devices, local_ip = DeviceService.scan_network()
    return {"devices": devices, "count": len(devices), "local_ip": local_ip}

@app.post("/api/start-screen-mirror")
async def start_mirror():
    global scrcpy_process
    if scrcpy_process: return {"status": "already_running"}
    try:
        # Full path to scrcpy
        scrcpy_path = r"C:\mobile-remote-tools\scrcpy-win64-v2.3.1\scrcpy.exe"
        scrcpy_process = subprocess.Popen(
            [scrcpy_path, "--no-audio", "--max-fps", "30", "--video-bit-rate", "2M"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        return {"status": "started", "pid": scrcpy_process.pid}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/stop-screen-mirror")
async def stop_mirror():
    global scrcpy_process
    if scrcpy_process:
        scrcpy_process.terminate()
        scrcpy_process = None
        return {"status": "stopped"}
    return {"status": "not_running"}

connected_clients = []
@app.websocket("/ws/{role}")
async def websocket_role_endpoint(websocket: WebSocket, role: str):
    await websocket.accept()
    websocket.role = role
    connected_clients.append(websocket)
    
    # Nếu mobile kết nối, báo cho controller
    if role == "mobile":
        for client in connected_clients:
            if getattr(client, 'role', None) == "controller":
                await client.send_json({"type": "mobile_connected"})

    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # Xử lý input event nếu là từ controller
            if role == "controller" and message.get("type") in ["tap", "swipe", "keyevent"]:
                await handle_input_event(message)

            # Chuyển tiếp tin nhắn giữa Controller và Mobile
            for client in connected_clients:
                if client != websocket:
                    await client.send_text(data)
    except WebSocketDisconnect:
        connected_clients.remove(websocket)

async def handle_input_event(event: dict):
    etype = event.get("type")
    # Ưu tiên dùng Bluetooth HID nếu đã kết nối
    # Nếu không có Bluetooth, fallback về ADB (cho user dev)
    
    if etype == "tap":
        await BluetoothService.send_click(event["x"], event["y"]) # Giả lập click chuột BT
        InputService.tap(event["x"], event["y"])
    elif etype == "swipe":
        await BluetoothService.send_swipe(event["x1"], event["y1"], event["x2"], event["y2"])
        InputService.swipe(event["x1"], event["y1"], event["x2"], event["y2"])
    elif etype == "keyevent":
        InputService.keyevent(event["keycode"])
    elif etype == "text":
        InputService.text(event["text"])

# Serve static files (Mount at the end to avoid overriding API routes)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(os.path.dirname(BASE_DIR), "web")

if os.path.exists(WEB_DIR):
    # Mount the entire web directory at root
    # html=True will automatically serve index.html for /
    app.mount("/", StaticFiles(directory=WEB_DIR, html=True), name="web")
else:
    print(f"WARNING: Web directory not found at {WEB_DIR}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
