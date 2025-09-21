import os
import time

import os

def tat_may():
    """Hàm thực hiện chức năng tắt máy"""
    print("tắt máy")
    # Tắt máy Windows ngay lập tức
    os.system("shutdown /s /t 0")

def get_desktop_path():
    """Tự động phát hiện đường dẫn desktop cho nhiều loại máy"""
    username = os.getenv('USERNAME')
    
    # Danh sách các đường dẫn desktop có thể có
    possible_paths = [
        # OneDrive Desktop (phổ biến trên Windows 10/11)
        os.path.join(os.getenv('USERPROFILE'), 'OneDrive', 'Desktop'),
        # Desktop thông thường
        os.path.join(os.getenv('USERPROFILE'), 'Desktop'),
        # Cách khác lấy desktop thông thường
        os.path.join(os.path.expanduser("~"), "Desktop"),
        # Đường dẫn cụ thể cho user hiện tại
        f"C:\\Users\\{username}\\OneDrive\\Desktop",
        f"C:\\Users\\{username}\\Desktop"
    ]
    
    # Kiểm tra từng đường dẫn và trả về đường dẫn đầu tiên tồn tại
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    # Nếu không tìm thấy, trả về desktop mặc định
    return os.path.join(os.path.expanduser("~"), "Desktop")

# Đợi 30 giây trước khi bắt đầu script
print("Script sẽ bắt đầu sau 30 giây...")
time.sleep(30)
print("Bắt đầu chạy script...")

# Tự động phát hiện đường dẫn desktop
desktop_path = get_desktop_path()
file_path = os.path.join(desktop_path, "tongtai.txt")
print(file_path)

try:
    # Kiểm tra xem file có tồn tại không
    if os.path.exists(file_path):
        # Đọc nội dung file
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read().strip()
        
        # Kiểm tra nội dung có đúng là "thôi thôi thôi" không
        print(content)
        if content == "thôi thôi thôi":
            # Xóa file nếu điều kiện đúng
            os.remove(file_path)
            print("File tongtai.txt đã được xóa thành công!")
        else:
            tat_may()
    else:
        tat_may()
        
except Exception as e:
    tat_may()
    print(f"Lỗi: {e}")