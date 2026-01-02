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

app = FastAPI(title="Mobile Remote Controller")

# CORS cho phép web gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (web frontend)
if os.path.exists("../web"):
    app.mount("/", StaticFiles(directory="../web", html=True), name="web")

# Global: scrcpy process
scrcpy_process = None
connected_clients = []


@app.get("/api/health")
async def health():
    """Health check endpoint"""
    return {"status": "ok", "scrcpy_running": scrcpy_process is not None}


@app.post("/api/start-screen-mirror")
async def start_mirror():
    """Khởi động scrcpy để mirror màn hình Android"""
    global scrcpy_process
    
    if scrcpy_process:
        return {"status": "already_running"}
    
    try:
        # Chạy scrcpy (cần ADB connected trước)
        scrcpy_process = subprocess.Popen(
            ["scrcpy", "--no-audio", "--max-fps", "30", "--bit-rate", "2M"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return {"status": "started", "pid": scrcpy_process.pid}
    except FileNotFoundError:
        return {"status": "error", "message": "scrcpy not installed"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.post("/api/stop-screen-mirror")
async def stop_mirror():
    """Dừng scrcpy"""
    global scrcpy_process
    
    if scrcpy_process:
        scrcpy_process.terminate()
        scrcpy_process = None
        return {"status": "stopped"}
    
    return {"status": "not_running"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket để gửi/nhận events real-time
    - Nhận touch events từ web
    - Gửi screen frames về web
    """
    await websocket.accept()
    connected_clients.append(websocket)
    
    try:
        while True:
            # Nhận event từ client (touch, swipe, keyboard)
            data = await websocket.receive_text()
            event = json.loads(data)
            
            # Xử lý event
            await handle_input_event(event)
            
            # Echo lại để confirm
            await websocket.send_json({"status": "received", "event": event["type"]})
            
    except WebSocketDisconnect:
        connected_clients.remove(websocket)
        print("Client disconnected")


async def handle_input_event(event: dict):
    """
    Xử lý input event và gửi tới Android qua ADB
    """
    event_type = event.get("type")
    
    if event_type == "tap":
        x, y = event["x"], event["y"]
        # Gửi tap command qua ADB
        subprocess.run(["adb", "shell", "input", "tap", str(x), str(y)])
        
    elif event_type == "swipe":
        x1, y1 = event["x1"], event["y1"]
        x2, y2 = event["x2"], event["y2"]
        duration = event.get("duration", 300)
        subprocess.run([
            "adb", "shell", "input", "swipe", 
            str(x1), str(y1), str(x2), str(y2), str(duration)
        ])
        
    elif event_type == "keyevent":
        keycode = event["keycode"]
        subprocess.run(["adb", "shell", "input", "keyevent", str(keycode)])
        
    elif event_type == "text":
        text = event["text"]
        subprocess.run(["adb", "shell", "input", "text", text])


@app.get("/api/devices")
async def list_devices():
    """Liệt kê các thiết bị Android đã kết nối"""
    try:
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True
        )
        
        lines = result.stdout.strip().split("\n")[1:]  # Bỏ header
        devices = [line.split()[0] for line in lines if line.strip()]
        
        return {"devices": devices}
    except Exception as e:
        return {"devices": [], "error": str(e)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
