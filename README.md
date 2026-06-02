# Tool Tra Cứu Sinh Viên - ĐH Đông Á

Tool web để tra cứu thông tin sinh viên và tạo message template tự động.

## Tính năng

✅ Đăng nhập tự động vào hệ thống QLTS Đông Á
✅ Tra cứu thông tin sinh viên theo số điện thoại
✅ Tự động tạo message template theo mẫu
✅ Copy message chỉ với 1 click
✅ Sync toàn bộ dữ liệu sinh viên vào cache (JSON)
✅ Tìm kiếm nhanh từ cache, không cần crawl lại

## Cài đặt

### Cách 1: Sử dụng script tự động (Khuyến nghị)

#### Linux/Mac:
```bash
cd /home/luanthnh/Public/Workspaces/tools/copy-message

# Chạy script setup (tự động tạo venv và cài packages)
bash setup.sh

# Chạy ứng dụng
bash run.sh
```

#### Windows:
```cmd
cd C:\path\to\copy-message

# Chạy script setup (tự động tạo venv và cài packages)
setup.bat

# Chạy ứng dụng
run.bat
```

### Cách 2: Cài đặt thủ công

#### 1. Cài đặt Chrome hoặc Chromium

**Linux/Mac:**
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install chromium-browser chromium-chromedriver

# hoặc Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f
```

**Windows:**
- Tải Chrome từ: https://www.google.com/chrome/

#### 2. Tạo virtual environment và cài đặt packages

**Linux/Mac:**
```bash
cd /home/luanthnh/Public/Workspaces/tools/copy-message

# Tạo venv
python3 -m venv venv

# Activate venv
source venv/bin/activate

# Cài đặt packages
pip install -r requirements.txt
```

**Windows:**
```cmd
cd C:\path\to\copy-message

# Tạo venv
python -m venv venv

# Activate venv
venv\Scripts\activate.bat

# Cài đặt packages
pip install -r requirements.txt
```

#### 3. Chạy ứng dụng

**Linux/Mac:**
```bash
# Đảm bảo venv đã được activate
source venv/bin/activate

# Chạy app
python app.py
```

**Windows:**
```cmd
# Đảm bảo venv đã được activate
venv\Scripts\activate.bat

# Chạy app
python app.py
```

Ứng dụng sẽ chạy tại: http://localhost:5000

## Hướng dẫn sử dụng

### Bước 1: Cấu hình đăng nhập
1. Mở website http://localhost:5000
2. Click vào "Cấu hình đăng nhập"
3. Nhập email và mật khẩu của hệ thống QLTS
4. Click "💾 Lưu thông tin đăng nhập"

### Bước 2: Sync dữ liệu (Khuyến nghị)
- Click nút "🔄 Sync All Data" để lấy toàn bộ dữ liệu sinh viên
- Quá trình này chạy 1 lần duy nhất, sau đó mọi tra cứu sẽ nhanh chóng từ cache
- Dữ liệu được lưu vào file `students_data.json`

### Bước 3: Tra cứu sinh viên
1. Nhập số điện thoại vào ô tìm kiếm
2. Click "🔍 Tìm kiếm" hoặc nhấn Enter
3. Xem thông tin và message template
4. Click "📋 Copy" để copy message

## Cấu trúc dữ liệu

### students_data.json
```json
{
  "0379228730": {
    "phone": "0379228730",
    "student_id": "707800",
    "password": "197084",
    "link_tts": "https://xts.donga.edu.vn/t/707800",
    "zalo_link": "https://zalo.me/g/guiiry445"
  }
}
```

### credentials.json
```json
{
  "email": "your-email@example.com",
  "password": "your-password"
}
```

## Template Message

```
Chào em,
Cô đã nhận được đăng ký quan tâm của em đến Trường ĐH Đông Á. Cô có liên hệ qua số điện thoại nhưng chưa kết nối được.

👉 Linkzalo ngành: [link zalo]

👉 Đồng thời, em kiểm tra lại thông tin cá nhân đã đăng ký tại đây:


https://xts.donga.edu.vn/t/[ID]
     Pass: [PASSWORD]
Ngoài ra: Chúc mừng em đã hoàn thành phiếu đăng ký xét tuyển & ghi danh học bổng! Hệ thống đã ghi nhận thông tin của em rồi. Em cứ yên tâm tập trung ôn tập thật tốt, sau khi có kết quả thi, chị sẽ liên hệ để hướng dẫn em cập nhật hồ sơ.
https://xts.donga.edu.vn/dkhocbong/register
Mọi thắc mắc về hồ sơ hoặc ngành học, em có thể nhắn tin trực tiếp tại đây nhé:


Thân mến!
```

## Troubleshooting

### Lỗi "chromium not found"
- Cài đặt lại Chrome/Chromium
- Hoặc sửa code để chỉ đường dẫn Chrome binary

### Lỗi đăng nhập thất bại
- Kiểm tra lại email/password
- Kiểm tra kết nối mạng
- Thử đăng nhập thủ công trên trình duyệt

### Sync All chạy quá lâu
- Bình thường, tùy số lượng sinh viên (có thể vài phút đến hàng chục phút)
- Dữ liệu sẽ được cache, lần sau tìm kiếm sẽ rất nhanh

## Lưu ý bảo mật

⚠️ File `credentials.json` chứa thông tin đăng nhập, không commit lên Git
⚠️ Chỉ chạy tool này trên máy cá nhân, không public ra internet
