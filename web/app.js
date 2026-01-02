// Mobile Remote Controller - Client
// Vanilla JS - USB/ADB Connection Only

const API_URL = window.location.origin;

let isConnected = false;
let devices = [];

console.log('=== App.js Loading ===');
console.log('API_URL:', API_URL);

// Elements
const statusEl = document.getElementById('status');
const btnConnect = document.getElementById('btn-connect');
const btnStartMirror = document.getElementById('btn-start-mirror');

console.log('Elements found:', {
    statusEl: !!statusEl,
    btnConnect: !!btnConnect,
    btnStartMirror: !!btnStartMirror
});

// Update status function
function updateStatus(status, text) {
    console.log('updateStatus:', status, text);
    if (statusEl) {
        statusEl.textContent = text;
        statusEl.className = 'status ' + status;
    }
}

// Connect to device via USB/ADB
if (btnConnect) {
    console.log('Attaching click handler to btnConnect');
    btnConnect.onclick = async () => {
        console.log('btnConnect clicked!');
        updateStatus('connecting', '⏳ Đang tìm thiết bị...');
        
        try {
            console.log('Fetching devices from API...');
            const res = await fetch(`${API_URL}/api/devices`);
            const data = await res.json();
            console.log('API response:', data);
            
            if (data.count === 0) {
                updateStatus('error', '❌ Không tìm thấy thiết bị');
                alert('❌ Không tìm thấy thiết bị ADB\n\n1. Cắm điện thoại vào máy tính bằng cáp USB\n2. Bật USB Debugging (Tùy chọn nhà phát triển)\n3. Cho phép kết nối khi điện thoại hỏi\n\nKiểm tra: Mở PowerShell và chạy "adb devices"');
                return;
            }
            
            devices = data.devices;
            isConnected = true;
            updateStatus('connected', `✅ Đã kết nối: ${devices[0]}`);
            btnConnect.textContent = '✅ Đã kết nối';
            btnConnect.disabled = true;
            btnStartMirror.disabled = false;
            
        } catch (err) {
            console.error('Error:', err);
            updateStatus('error', '❌ Lỗi kết nối: ' + err.message);
            alert('Lỗi: ' + err.message);
        }
    };
} else {
    console.error('btnConnect not found!');
}

// Start screen mirroring
if (btnStartMirror) {
    console.log('Attaching click handler to btnStartMirror');
    btnStartMirror.onclick = async () => {
        console.log('btnStartMirror clicked!');
        updateStatus('connecting', '⏳ Đang khởi động màn hình...');
        
        try {
            console.log('Starting screen mirror...');
            const res = await fetch(`${API_URL}/api/start-screen-mirror`, { method: 'POST' });
            const data = await res.json();
            console.log('Mirror response:', data);
            
            if (data.status === 'started' || data.status === 'already_running') {
                updateStatus('connected', '✅ Màn hình đang chạy! Cửa sổ scrcpy đã mở.');
                btnStartMirror.textContent = '⏹ Dừng màn hình';
                btnStartMirror.onclick = stopMirror;
            } else {
                updateStatus('error', '❌ Không thể khởi động: ' + (data.message || 'Unknown error'));
                alert('❌ Không thể khởi động scrcpy\n\n' + (data.message || 'Kiểm tra xem scrcpy đã được cài đặt chưa'));
            }
        } catch (err) {
            console.error('Error:', err);
            updateStatus('error', '❌ Lỗi: ' + err.message);
            alert('Lỗi: ' + err.message);
        }
    };
} else {
    console.error('btnStartMirror not found!');
}

// Stop screen mirroring
async function stopMirror() {
    console.log('Stopping mirror...');
    try {
        const res = await fetch(`${API_URL}/api/stop-screen-mirror`, { method: 'POST' });
        const data = await res.json();
        console.log('Stop response:', data);
        updateStatus('connected', '✅ Đã dừng màn hình');
        btnStartMirror.textContent = '📱 Bật màn hình';
        btnStartMirror.onclick = async () => {
            location.reload();
        };
    } catch (err) {
        console.error('Stop error:', err);
    }
}

console.log('=== App.js Loaded Successfully ===');
