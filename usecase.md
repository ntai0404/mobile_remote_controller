# Use Case: Web-based Mobile Remote Controller via Bluetooth

## 1. Giới thiệu
Tài liệu này mô tả các trường hợp sử dụng (use cases) cho ứng dụng web cho phép người dùng điều khiển điện thoại di động từ xa thông qua kết nối Bluetooth. Người dùng có thể tương tác với điện thoại như thể đang cầm trực tiếp trên tay, bao gồm cả khi màn hình điện thoại đang tắt.

## 2. Các Tác nhân (Actors)
*   **Người dùng (User):** Người vận hành giao diện web để điều khiển điện thoại.
*   **Điện thoại mục tiêu (Target Phone):** Thiết bị Android hoặc iOS được điều khiển.

## 3. Danh sách các Use Case

### UC1: Kết nối thiết bị (Connect to Device)
*   **Mô tả:** Người dùng thiết lập kết nối Bluetooth giữa trình duyệt web và điện thoại.
*   **Luồng chính:**
    1. Người dùng nhấn nút "Kết nối" trên giao diện web.
    2. Trình duyệt yêu cầu quyền truy cập Bluetooth (Web Bluetooth API).
    3. Người dùng chọn điện thoại từ danh sách thiết bị khả dụng.
    4. Hệ thống thiết lập kênh truyền dữ liệu bảo mật.
*   **Kết quả:** Kết nối được thiết lập thành công.

### UC2: Truyền hình ảnh màn hình (Screen Mirroring)
*   **Mô tả:** Hiển thị nội dung màn hình điện thoại lên giao diện web theo thời gian thực.
*   **Luồng chính:**
    1. Sau khi kết nối, điện thoại bắt đầu gửi luồng dữ liệu hình ảnh.
    2. Giao diện web giải mã và hiển thị hình ảnh trên canvas/video element.
    3. Đảm bảo độ trễ thấp (Low Latency) để trải nghiệm mượt mà.
*   **Trường hợp đặc biệt:** Nếu màn hình điện thoại đang tắt, hệ thống vẫn có thể lấy dữ liệu frame buffer hoặc tự động bật màn hình (tùy cấu hình).

### UC3: Điều khiển tương tác (Remote Interaction)
*   **Mô tả:** Người dùng thực hiện các thao tác trên web và được phản ánh lên điện thoại.
*   **Các hành động hỗ trợ:**
    *   **Chạm (Tap):** Click chuột trên web tương ứng với chạm trên điện thoại.
    *   **Vuốt (Swipe/Scroll):** Kéo chuột hoặc dùng con lăn để lướt TikTok, Facebook.
    *   **Nhấn giữ (Long Press):** Giữ chuột để thực hiện các lệnh đặc biệt.
    *   **Nhập liệu (Keyboard):** Sử dụng bàn phím máy tính để gõ văn bản trên điện thoại.
*   **Kết quả:** Điện thoại thực hiện hành động tương ứng ngay lập tức.

### UC4: Điều khiển khi màn hình tắt (Background/Lock Screen Control)
*   **Mô tả:** Cho phép người dùng tương tác ngay cả khi điện thoại đang ở chế độ chờ.
*   **Luồng chính:**
    1. Người dùng gửi lệnh "Wake up" từ web.
    2. Điện thoại sáng màn hình hoặc mở khóa (nếu được cấu hình).
    3. Người dùng có thể thực hiện mọi thao tác mà không cần chạm vào điện thoại vật lý.

### UC5: Chơi game và Ứng dụng giải trí (Gaming & Entertainment)
*   **Mô tả:** Tối ưu hóa cho các tác vụ yêu cầu tốc độ cao như chơi game hoặc xem video ngắn.
*   **Tính năng:**
    *   Hỗ trợ đa điểm (Multi-touch simulation).
    *   Phím tắt (Key mapping) cho các trò chơi.
    *   Chế độ Fullscreen trên trình duyệt để tăng trải nghiệm.

## 4. Yêu cầu kỹ thuật sơ bộ
*   **Web:** Sử dụng Web Bluetooth API, WebRTC (nếu cần truyền video chất lượng cao).
*   **Mobile:** Cần một ứng dụng "Agent" chạy trên điện thoại để nhận lệnh và truyền hình ảnh (Accessibility Services trên Android).
