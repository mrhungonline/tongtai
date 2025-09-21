# TongTai Script

Script Python tự động kiểm tra file `tongtai.txt` trên desktop và thực hiện tắt máy Windows nếu cần thiết.

## Chức năng

- **Delay khởi động**: Script sẽ đợi 30 giây trước khi bắt đầu chạy
- **Tự động phát hiện desktop**: Hỗ trợ nhiều loại desktop (OneDrive Desktop, Desktop thường)
- **Kiểm tra file**: Tìm và đọc file `tongtai.txt` trên desktop
- **Logic điều kiện**: 
  - Nếu file tồn tại và có nội dung "thôi thôi thôi" → Xóa file và kết thúc
  - Nếu file không tồn tại hoặc có nội dung khác → Tắt máy
- **Tắt máy Windows**: Sử dụng lệnh `shutdown /s /t 0` để tắt máy ngay lập tức

## Cách sử dụng

1. Chạy script:
   ```bash
   python tongtai.py
   ```

2. Script sẽ thông báo và đợi 30 giây trước khi bắt đầu

3. Để ngăn việc tắt máy, tạo file `tongtai.txt` trên desktop với nội dung chính xác là:
   ```
   thôi thôi thôi
   ```

## Cấu trúc code

- `tat_may()`: Hàm thực hiện tắt máy Windows
- `get_desktop_path()`: Hàm tự động phát hiện đường dẫn desktop
- Logic chính: Kiểm tra file và thực hiện hành động tương ứng

## Lưu ý quan trọng

⚠️ **CẢNH BÁO**: Script này sẽ thực sự tắt máy Windows khi chạy!

- Đảm bảo lưu tất cả công việc trước khi chạy
- Để hủy lệnh tắt máy đã được kích hoạt, chạy `shutdown /a` trong Command Prompt
- Kiểm tra kỹ nội dung file `tongtai.txt` (phải chính xác là "thôi thôi thôi")

## Yêu cầu hệ thống

- Windows OS
- Python 3.x
- Quyền admin để thực hiện lệnh shutdown

## Phiên bản

- v1.0: Phiên bản đầu tiên với đầy đủ chức năng