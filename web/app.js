// Mobile Remote Controller - Client
// Vanilla JS, không dùng framework

const API_URL = window.location.origin;
const WS_URL = `ws://${window.location.host}/ws`;

let ws = null;
let isConnected = false;
let touchStartX = 0, touchStartY = 0;

// Elements
const statusEl = document.getElementById('status');
const btnConnect = document.getElementById('btn-connect');
const btnDevices = document.getElementById('btn-devices');
const btnStartMirror = document.getElementById('btn-start-mirror');
const btnStopMirror = document.getElementById('btn-stop-mirror');
const deviceListEl = document.getElementById('device-list');
const devicesEl = document.getElementById('devices');
const canvas = document.getElementById('screen');
const ctx = canvas.getContext('2d');

// WebSocket connection
function connectWebSocket() {
    ws = new WebSocket(WS_URL);
    
    ws.onopen = () => {
        isConnected = true;
        updateStatus('connected', '✅ Đã kết nối');
        btnConnect.textContent = '🔌 Ngắt kết nối';
        btnStartMirror.disabled = false;
        btnStopMirror.disabled = false;
    };
    
    ws.onclose = () => {
        isConnected = false;
        updateStatus('disconnected', '❌ Mất kết nối');
        btnConnect.textContent = '🔌 Kết nối';
        btnStartMirror.disabled = true;
        btnStopMirror.disabled = true;
    };
    
    ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        console.log('Received:', data);
        
        // Xử lý nhận frame từ server (nếu có)
        if (data.frame) {
            drawFrame(data.frame);
        }
    };
    
    ws.onerror = (error) => {
        console.error('WebSocket error:', error);
        updateStatus('error', '⚠️ Lỗi kết nối');
    };
}

function disconnectWebSocket() {
    if (ws) {
        ws.close();
        ws = null;
    }
}

function updateStatus(status, text) {
    statusEl.textContent = text;
    statusEl.className = 'status ' + status;
}

// API calls
async function fetchDevices() {
    try {
        const res = await fetch(`${API_URL}/api/devices`);
        const data = await res.json();
        
        if (data.devices.length === 0) {
            devicesEl.innerHTML = '<li>Không tìm thấy thiết bị. Kiểm tra ADB!</li>';
        } else {
            devicesEl.innerHTML = data.devices
                .map(d => `<li>✅ ${d}</li>`)
                .join('');
        }
        
        deviceListEl.style.display = 'block';
    } catch (err) {
        alert('Lỗi: ' + err.message);
    }
}

async function startMirror() {
    try {
        const res = await fetch(`${API_URL}/api/start-screen-mirror`, {
            method: 'POST'
        });
        const data = await res.json();
        
        if (data.status === 'started') {
            alert('✅ Đã bật screen mirroring!');
        } else if (data.status === 'already_running') {
            alert('ℹ️ Đã chạy rồi!');
        } else {
            alert('❌ Lỗi: ' + data.message);
        }
    } catch (err) {
        alert('Lỗi: ' + err.message);
    }
}

async function stopMirror() {
    try {
        const res = await fetch(`${API_URL}/api/stop-screen-mirror`, {
            method: 'POST'
        });
        const data = await res.json();
        alert('⏹️ Đã dừng: ' + data.status);
    } catch (err) {
        alert('Lỗi: ' + err.message);
    }
}

// Canvas interactions
canvas.addEventListener('mousedown', (e) => {
    const rect = canvas.getBoundingClientRect();
    touchStartX = (e.clientX - rect.left) * (canvas.width / rect.width);
    touchStartY = (e.clientY - rect.top) * (canvas.height / rect.height);
});

canvas.addEventListener('mouseup', (e) => {
    const rect = canvas.getBoundingClientRect();
    const x = (e.clientX - rect.left) * (canvas.width / rect.width);
    const y = (e.clientY - rect.top) * (canvas.height / rect.height);
    
    // Nếu di chuyển ít = tap, nhiều = swipe
    const dx = Math.abs(x - touchStartX);
    const dy = Math.abs(y - touchStartY);
    
    if (dx < 10 && dy < 10) {
        // Tap
        sendEvent({ type: 'tap', x: Math.round(x), y: Math.round(y) });
    } else {
        // Swipe
        sendEvent({
            type: 'swipe',
            x1: Math.round(touchStartX),
            y1: Math.round(touchStartY),
            x2: Math.round(x),
            y2: Math.round(y),
            duration: 300
        });
    }
});

// Touch support for mobile
canvas.addEventListener('touchstart', (e) => {
    e.preventDefault();
    const rect = canvas.getBoundingClientRect();
    const touch = e.touches[0];
    touchStartX = (touch.clientX - rect.left) * (canvas.width / rect.width);
    touchStartY = (touch.clientY - rect.top) * (canvas.height / rect.height);
});

canvas.addEventListener('touchend', (e) => {
    e.preventDefault();
    const rect = canvas.getBoundingClientRect();
    const touch = e.changedTouches[0];
    const x = (touch.clientX - rect.left) * (canvas.width / rect.width);
    const y = (touch.clientY - rect.top) * (canvas.height / rect.height);
    
    const dx = Math.abs(x - touchStartX);
    const dy = Math.abs(y - touchStartY);
    
    if (dx < 10 && dy < 10) {
        sendEvent({ type: 'tap', x: Math.round(x), y: Math.round(y) });
    } else {
        sendEvent({
            type: 'swipe',
            x1: Math.round(touchStartX),
            y1: Math.round(touchStartY),
            x2: Math.round(x),
            y2: Math.round(y),
            duration: 300
        });
    }
});

// Keyboard support
document.addEventListener('keydown', (e) => {
    if (isConnected && e.target.tagName !== 'INPUT') {
        // Map keyboard to Android keycodes
        const keyMap = {
            'Backspace': 67,  // KEYCODE_DEL
            'Enter': 66,      // KEYCODE_ENTER
            'Escape': 4,      // KEYCODE_BACK
            'Home': 3         // KEYCODE_HOME
        };
        
        if (keyMap[e.key]) {
            e.preventDefault();
            sendEvent({ type: 'keyevent', keycode: keyMap[e.key] });
        } else if (e.key.length === 1) {
            // Text input
            sendEvent({ type: 'text', text: e.key });
        }
    }
});

function sendEvent(event) {
    if (ws && isConnected) {
        ws.send(JSON.stringify(event));
        console.log('Sent event:', event);
    }
}

function drawFrame(frameData) {
    // TODO: Vẽ frame từ server (base64 hoặc binary)
    // const img = new Image();
    // img.onload = () => ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
    // img.src = 'data:image/jpeg;base64,' + frameData;
}

// Button handlers
btnConnect.onclick = () => {
    if (isConnected) {
        disconnectWebSocket();
    } else {
        connectWebSocket();
    }
};

btnDevices.onclick = fetchDevices;
btnStartMirror.onclick = startMirror;
btnStopMirror.onclick = stopMirror;

// PWA: Install prompt
let deferredPrompt;
window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    
    // Hiện nút install (optional)
    console.log('PWA can be installed');
});

// Service Worker registration
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/service-worker.js')
        .then(() => console.log('Service Worker registered'))
        .catch(err => console.log('SW registration failed:', err));
}
