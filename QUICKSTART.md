# Mobile Remote Controller - Quick Start

## 🚀 Cài đặt tự động (Khuyên dùng)

### Chạy 1 lệnh duy nhất:
```powershell
# Mở PowerShell với quyền Admin và chạy:
Set-ExecutionPolicy Bypass -Scope Process -Force; .\setup.ps1
```

Script sẽ tự động:
- ✅ Tải ADB và scrcpy
- ✅ Cài đặt vào `C:\mobile-remote-tools`
- ✅ Thêm vào PATH
- ✅ Kiểm tra hoạt động

**Thời gian:** ~2-3 phút (tùy tốc độ mạng)

---

## 📱 Sử dụng

### 1. Chuẩn bị điện thoại (1 lần duy nhất):
```
Cài đặt → Về điện thoại → Nhấn 7 lần vào "Số bản dựng"
→ Tùy chọn nhà phát triển → Bật "USB Debugging"
```

### 2. Khởi động server:
```bash
python backend/main.py
```

### 3. Mở trình duyệt:
```
http://localhost:8000
```

### 4. Kết nối:
1. Cắm điện thoại vào máy tính
2. Nhấn "Kết nối điện thoại (USB)"
3. Nhấn "Bật màn hình"
4. Điều khiển!

---

## ❓ So sánh các phương án

| Phương án | Cài đặt | Độ phức tạp | Hiệu suất |
|-----------|---------|-------------|-----------|
| **USB + ADB + scrcpy** (Hiện tại) | Script tự động | ⭐⭐⭐⭐⭐ Dễ | ⚡ Nhanh nhất |
| WebRTC + Native App | Build APK | ⭐⭐ Khó | ⚡⚡ Trung bình |
| Pure Web (TeamViewer-like) | Cần server | ⭐ Rất khó | ⚡⚡⚡ Lag |

---

## 🎯 Kết luận

**Phương án USB + ADB** là:
- ✅ Đơn giản nhất cho user cuối (chỉ chạy 1 script)
- ✅ Nhanh và ổn định nhất
- ✅ Không cần cài app trên điện thoại
- ⚠️ Cần setup lần đầu (nhưng đã tự động hóa)

**Thay thế:**
- Nếu muốn "zero install" → Phải xây dựng cloud service (phức tạp + tốn tiền)
- Nếu muốn wireless → Cần build native app cho Android (phức tạp)
