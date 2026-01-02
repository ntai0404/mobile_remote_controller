# 📱 Hướng dẫn kích hoạt USB Debugging (CHỈ LÀM 1 LẦN DUY NHẤT)

## ⚠️ Quan trọng
**USB Debugging CHỈ CẦN BẬT 1 LẦN DUY NHẤT!**  
Sau khi bật xong, lần sau chỉ cần **cắm dây là dùng được ngay** - không cần làm lại.

---

## 🎯 Các bước thực hiện (5 phút)

### Bước 1: Bật chế độ Developer (30 giây)
```
📱 Cài đặt → Về điện thoại → Nhấn 7 lần vào "Số bản dựng"
```
- Samsung: `Cài đặt → Giới thiệu điện thoại → Thông tin phần mềm → Số bản dựng`
- Xiaomi: `Cài đặt → Giới thiệu điện thoại → Phiên bản MIUI`
- Oppo/Realme: `Cài đặt → Giới thiệu điện thoại → Phiên bản`
- Vivo: `Cài đặt → Thêm cài đặt → Giới thiệu điện thoại → Phiên bản phần mềm`

**Kết quả:** Sẽ hiện thông báo *"Bạn đã là nhà phát triển!"*

### Bước 2: Bật USB Debugging (30 giây)
```
📱 Cài đặt → Tùy chọn nhà phát triển → USB Debugging = ON
```

### Bước 3: Kết nối máy tính (1 phút)
1. **Cắm dây USB** vào máy tính
2. Trên điện thoại chọn **"Transfer files"** (hoặc MTP)
3. Sẽ hiện popup: **"Allow USB debugging?"**
4. ✅ **Tích vào**: "Always allow from this computer"
5. Nhấn **"OK"**

### Bước 4: Kiểm tra kết nối
```powershell
.\check-device.ps1
```

Nếu thấy `✅ ĐÃ KẾT NỐI THÀNH CÔNG!` → Xong!

---

## 🚀 Sử dụng (chỉ 10 giây mỗi lần sau)

**Lần sau chỉ cần:**
1. Cắm dây USB
2. Chạy: `.\start.ps1`
3. Mở trình duyệt: http://localhost:8000
4. Click "Kết nối" → "Bật màn hình"

**KHÔNG CẦN** bật lại Developer Options!

---

## ❓ Troubleshooting

### "unauthorized" - Thiết bị chưa cho phép
**Nguyên nhân:** Chưa nhấn "Allow" trên popup  
**Giải pháp:** Nhấn "Always allow" và "OK" trên điện thoại

### "no devices" - Không tìm thấy thiết bị
**Nguyên nhân:** 
- Chưa bật USB Debugging
- Dây USB không hỗ trợ truyền dữ liệu (chỉ sạc)
- Driver USB chưa cài

**Giải pháp:**
1. Kiểm tra USB Debugging đã bật chưa
2. Thử dây USB khác
3. Rút dây ra cắm lại, chọn "Transfer files"

### "device offline"
**Giải pháp:**
```powershell
adb kill-server
adb start-server
```

---

## 🔒 Bảo mật

**USB Debugging có an toàn không?**
- ✅ **AN TOÀN** nếu chỉ cho phép máy tính của bạn
- ⚠️ KHÔNG nhấn "Allow" trên máy tính lạ
- 💡 Có thể tắt USB Debugging sau khi dùng xong (nhưng không cần thiết)

**Tắt USB Debugging:**
```
Cài đặt → Tùy chọn nhà phát triển → USB Debugging = OFF
```

---

## 📝 Ghi chú

- **Chỉ cần làm 1 lần duy nhất** trên mỗi máy tính
- Sau đó chỉ cần cắm dây là dùng được ngay
- Developer Options không ảnh hưởng gì đến điện thoại
- Có thể tắt bất cứ lúc nào nếu không dùng nữa

---

Made with ❤️ - Contact: ntai0404@gmail.com
