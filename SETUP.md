# Hướng dẫn cài đặt Mobile Remote Controller

## 🔧 Yêu cầu hệ thống

### 1. Cài đặt ADB (Android Debug Bridge)

#### Windows:
```powershell
# Cách 1: Dùng Chocolatey
choco install adb

# Cách 2: Tải về thủ công
# 1. Tải từ: https://developer.android.com/tools/releases/platform-tools
# 2. Giải nén vào C:\platform-tools
# 3. Thêm vào PATH:
setx PATH "%PATH%;C:\platform-tools"
```

#### Kiểm tra ADB:
```bash
adb version
# Nên hiển thị: Android Debug Bridge version 1.0.41 (hoặc mới hơn)
```

### 2. Cài đặt scrcpy (Screen Copy)

#### Windows:
```powershell
# Cách 1: Dùng Chocolatey
choco install scrcpy

# Cách 2: Dùng Scoop
scoop install scrcpy

# Cách 3: Tải thủ công
# https://github.com/Genymobile/scrcpy/releases
# Giải nén và thêm vào PATH
```

#### Kiểm tra scrcpy:
```bash
scrcpy --version
# Nên hiển thị: scrcpy 2.x
```

## 📱 Cài đặt trên điện thoại Android

### Bật USB Debugging (Chỉ làm 1 lần):

1. **Mở Developer Options:**
   - Vào: `Cài đặt` → `Về điện thoại`
   - Nhấn 7 lần vào **"Số bản dựng"** (Build number)
   - Nhập mật khẩu nếu được hỏi

2. **Bật USB Debugging:**
   - Quay lại `Cài đặt` → `Tùy chọn nhà phát triển`
   - Bật **"USB Debugging"**

3. **Cắm cáp USB:**
   - Cắm điện thoại vào máy tính
   - Trên điện thoại, chọn **"Cho phép"** khi hỏi "Allow USB debugging?"

## 🚀 Chạy ứng dụng

### 1. Khởi động server:
```bash
python backend/main.py
```

### 2. Mở trình duyệt:
```
http://localhost:8000
```

### 3. Sử dụng:
1. Nhấn **"Kết nối điện thoại (USB)"**
2. Nhấn **"Bật màn hình"**
3. Cửa sổ scrcpy sẽ mở ra
4. Click/vuốt để điều khiển!

## ❓ Khắc phục lỗi

### Lỗi: "adb: command not found"
→ ADB chưa được cài đặt hoặc chưa có trong PATH

### Lỗi: "No devices found"
→ Kiểm tra:
- Đã cắm cáp USB?
- Đã bật USB Debugging?
- Đã cho phép kết nối trên điện thoại?
- Chạy `adb devices` để xem danh sách

### Lỗi: "scrcpy not found"
→ scrcpy chưa được cài đặt

### Lỗi: "unauthorized"
→ Nhấn "Cho phép" trên điện thoại và chạy lại `adb devices`

## 📚 Tài liệu tham khảo

- ADB: https://developer.android.com/tools/adb
- scrcpy: https://github.com/Genymobile/scrcpy
