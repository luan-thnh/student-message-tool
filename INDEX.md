# 📚 TÀI LIỆU HOÀN CHỈNH - COPY MESSAGE TOOL

## 🎯 MỤC ĐÍCH
Tool web tự động tra cứu thông tin sinh viên từ hệ thống QLTS Đông Á và tạo message template để gửi Zalo.

## 📦 CÀI ĐẶT LOCAL

### Cài đặt nhanh
```bash
cd /home/luanthnh/Public/Workspaces/tools/copy-message
bash setup.sh
bash run.sh
# Truy cập: http://localhost:5000
```

### Cài đặt thủ công
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## 🌐 DEPLOY LÊN WEB

### Phương án 1: VPS với script tự động (Dễ nhất)
```bash
# Upload code lên VPS
scp -r copy-message user@server-ip:/home/user/

# SSH vào VPS
ssh user@server-ip

# Chạy script deploy
cd /home/user/copy-message
bash deploy.sh
```

Script sẽ tự động:
- Cài Chrome, Python, Nginx
- Setup venv và cài packages
- Tạo systemd service
- Cấu hình Nginx
- (Tùy chọn) Cài SSL Let's Encrypt
- (Tùy chọn) Cấu hình firewall

### Phương án 2: Docker
```bash
docker-compose up -d
```

### Phương án 3: Ngrok (Test nhanh)
```bash
bash run.sh
# Terminal khác:
ngrok http 5000
```

## 📁 CẤU TRÚC FILES

```
copy-message/
├── app.py                    # Backend Flask + Selenium
├── templates/
│   └── index.html           # Giao diện web
├── requirements.txt         # Python packages
├── setup.sh                 # Script cài đặt local
├── run.sh                   # Script chạy local
├── deploy.sh               # Script deploy VPS (tự động)
├── Dockerfile              # Docker image
├── docker-compose.yml      # Docker compose
├── Procfile                # Heroku deploy
├── nginx.conf              # Nginx config template
├── copy-message.service    # Systemd service template
├── .gitignore              # Git ignore
│
├── README.md               # Hướng dẫn chi tiết
├── DEPLOY.md               # Hướng dẫn deploy
├── QUICKSTART.md           # Hướng dẫn nhanh
├── STRUCTURE.md            # Cấu trúc dự án
├── CHECKLIST.md            # Checklist hoàn thành
└── SUMMARY.txt             # Tóm tắt

# Files tự động tạo:
├── credentials.json        # Lưu email/password QLTS
├── students_data.json      # Cache dữ liệu sinh viên
└── venv/                   # Virtual environment
```

## 🔧 QUẢN LÝ SERVICE (SAU KHI DEPLOY)

```bash
# Xem status
sudo systemctl status copy-message

# Start/Stop/Restart
sudo systemctl start copy-message
sudo systemctl stop copy-message
sudo systemctl restart copy-message

# Xem logs
sudo journalctl -u copy-message -f

# Enable/Disable tự động chạy khi boot
sudo systemctl enable copy-message
sudo systemctl disable copy-message
```

## 🔍 TROUBLESHOOTING

### Local
- **Lỗi "command not found: pip"**: Chạy `sudo apt install python3-venv`
- **Lỗi "Chrome not found"**: Chạy `sudo apt install chromium-browser chromium-chromedriver`

### Deploy
- **Service không start**: Kiểm tra logs `sudo journalctl -u copy-message -f`
- **Nginx 502 Bad Gateway**: Kiểm tra service đang chạy `sudo systemctl status copy-message`
- **Port 5000 bị chiếm**: Thay port trong app.py và service file

## 🔒 BẢO MẬT

### Thêm Basic Authentication
Thêm vào app.py để yêu cầu login:
```python
from flask_httpauth import HTTPBasicAuth
auth = HTTPBasicAuth()

@auth.verify_password
def verify_password(username, password):
    return username == "admin" and password == "your-password"

@app.route('/')
@auth.login_required
def index():
    return render_template('index.html')
```

### Giới hạn IP trong Nginx
```nginx
location / {
    allow 123.123.123.123;  # IP công ty
    deny all;
    proxy_pass http://127.0.0.1:5000;
}
```

## 📊 API ENDPOINTS

- `GET /` - Trang chủ
- `POST /api/save-credentials` - Lưu thông tin đăng nhập
- `GET /api/get-credentials` - Lấy credentials đã lưu
- `POST /api/search` - Tìm kiếm sinh viên (body: {phone: "0xxx"})
- `POST /api/sync-all` - Sync toàn bộ dữ liệu

## 💡 TIPS

1. **Sync All trước** để tìm kiếm nhanh hơn
2. **Sync All lưu từng sinh viên ngay** - không sợ bị ngắt giữa chừng
3. **Badge màu xanh** = Từ cache (nhanh)
4. **Badge màu vàng** = Live data (chậm hơn)
5. **Nhấn Enter** trong ô SĐT để tìm nhanh

## 🔗 LIÊN KẾT NHANH

| File | Mục đích |
|------|----------|
| `README.md` | Hướng dẫn đầy đủ |
| `DEPLOY.md` | Hướng dẫn deploy chi tiết |
| `QUICKSTART.md` | Bắt đầu nhanh 3 bước |

## 📞 HỖ TRỢ

Nếu có vấn đề:
1. Xem file `README.md` - Hướng dẫn chi tiết
2. Xem file `DEPLOY.md` - Hướng dẫn deploy
3. Kiểm tra logs: `sudo journalctl -u copy-message -f`
4. Kiểm tra service: `sudo systemctl status copy-message`

---

**Phát triển bởi**: Claude AI Assistant
**Ngày tạo**: 2026-06-02
**Phiên bản**: 1.0
