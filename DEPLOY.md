# 🌐 Hướng dẫn Deploy lên Web

## ⚠️ Lưu ý quan trọng trước khi deploy

**Tool này sử dụng Selenium với Chrome/Chromium** nên cần:
- Môi trường server hỗ trợ cài Chrome/Chromium
- RAM đủ để chạy headless browser (tối thiểu 1GB, khuyến nghị 2GB+)
- Không nên deploy lên shared hosting thông thường

---

## 🚀 Phương án 1: VPS/Cloud Server (Khuyến nghị)

### Các nhà cung cấp phù hợp:
- **DigitalOcean** (Droplet $6/tháng)
- **Vultr** ($6/tháng)
- **Linode** ($5/tháng)
- **AWS EC2** (t2.micro free tier - nhưng RAM hơi ít)
- **Google Cloud Compute Engine**
- **Azure VM**

### Bước triển khai trên Ubuntu VPS:

#### 1. Chuẩn bị VPS
```bash
# SSH vào VPS
ssh user@your-server-ip

# Update hệ thống
sudo apt update && sudo apt upgrade -y

# Cài đặt dependencies
sudo apt install -y python3 python3-venv python3-pip nginx chromium-browser chromium-chromedriver git
```

#### 2. Upload code lên server
```bash
# Cách 1: Dùng git (khuyến nghị)
cd /home/user
git clone <your-repo-url> copy-message
cd copy-message

# Cách 2: Dùng scp từ máy local
# scp -r /home/luanthnh/Public/Workspaces/tools/copy-message user@your-server-ip:/home/user/
```

#### 3. Setup ứng dụng
```bash
cd /home/user/copy-message
bash setup.sh
```

#### 4. Cấu hình Gunicorn (Production WSGI server)
```bash
# Cài Gunicorn trong venv
source venv/bin/activate
pip install gunicorn

# Test chạy
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

#### 5. Tạo systemd service (chạy tự động)
```bash
sudo nano /etc/systemd/system/copy-message.service
```

Nội dung file:
```ini
[Unit]
Description=Copy Message Tool
After=network.target

[Service]
User=user
Group=www-data
WorkingDirectory=/home/user/copy-message
Environment="PATH=/home/user/copy-message/venv/bin"
ExecStart=/home/user/copy-message/venv/bin/gunicorn -w 2 -b 127.0.0.1:5000 app:app

[Install]
WantedBy=multi-user.target
```

Kích hoạt service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable copy-message
sudo systemctl start copy-message
sudo systemctl status copy-message
```

#### 6. Cấu hình Nginx (Reverse Proxy)
```bash
sudo nano /etc/nginx/sites-available/copy-message
```

Nội dung file:
```nginx
server {
    listen 80;
    server_name your-domain.com;  # Hoặc IP của bạn

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Tăng timeout cho Sync All
        proxy_read_timeout 600s;
        proxy_connect_timeout 600s;
        proxy_send_timeout 600s;
    }
}
```

Kích hoạt Nginx:
```bash
sudo ln -s /etc/nginx/sites-available/copy-message /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 7. (Tùy chọn) Cài SSL với Let's Encrypt
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### ✅ Truy cập
- HTTP: `http://your-domain.com` hoặc `http://your-ip`
- HTTPS: `https://your-domain.com` (nếu đã cài SSL)

---

## 🐳 Phương án 2: Docker (Khuyến nghị cho Pro)

### Tạo Dockerfile
```dockerfile
FROM python:3.11-slim

# Cài Chrome và dependencies
RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "--timeout", "600", "app:app"]
```

### Tạo docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    volumes:
      - ./credentials.json:/app/credentials.json
      - ./students_data.json:/app/students_data.json
    environment:
      - FLASK_ENV=production
    restart: unless-stopped
```

### Deploy
```bash
docker-compose up -d
```

---

## ☁️ Phương án 3: PaaS (Có giới hạn)

### Heroku (⚠️ Cần buildpack đặc biệt cho Chrome)
```bash
# Tạo Procfile
echo "web: gunicorn -w 2 -b 0.0.0.0:\$PORT --timeout 600 app:app" > Procfile

# Deploy
heroku create your-app-name
heroku buildpacks:add --index 1 heroku/python
heroku buildpacks:add --index 2 https://github.com/heroku/heroku-buildpack-google-chrome
heroku buildpacks:add --index 3 https://github.com/heroku/heroku-buildpack-chromedriver
git push heroku main
```

### Railway/Render (Tương tự Heroku)
- Hỗ trợ Docker
- Có thể cần config đặc biệt cho Chrome

---

## 🏠 Phương án 4: Deploy local với Public URL

### Sử dụng Ngrok (Nhanh nhất cho test)
```bash
# Cài ngrok
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz
tar -xvzf ngrok-v3-stable-linux-amd64.tgz
sudo mv ngrok /usr/local/bin/

# Đăng ký tài khoản tại https://ngrok.com và lấy authtoken
ngrok config add-authtoken <your-token>

# Chạy app
bash run.sh

# Ở terminal khác
ngrok http 5000
```

Ngrok sẽ cho bạn URL public: `https://xxx.ngrok.io`

### Sử dụng LocalTunnel
```bash
npm install -g localtunnel
bash run.sh
# Ở terminal khác
lt --port 5000
```

---

## 📊 So sánh các phương án

| Phương án | Chi phí | Độ khó | Khuyến nghị |
|-----------|---------|--------|-------------|
| VPS | $5-10/tháng | Trung bình | ⭐⭐⭐⭐⭐ Tốt nhất |
| Docker + VPS | $5-10/tháng | Khó | ⭐⭐⭐⭐ Nếu biết Docker |
| Heroku/Railway | $7+/tháng | Dễ | ⭐⭐⭐ OK cho test |
| Ngrok | Free (có giới hạn) | Rất dễ | ⭐⭐ Chỉ cho test |

---

## 🔒 Bảo mật khi deploy

### 1. Thêm authentication (khuyến nghị)
Tool hiện không có login, nên thêm basic auth:

```python
# Thêm vào app.py
from flask_httpauth import HTTPBasicAuth
from werkzeug.security import generate_password_hash, check_password_hash

auth = HTTPBasicAuth()

users = {
    "admin": generate_password_hash("your-strong-password")
}

@auth.verify_password
def verify_password(username, password):
    if username in users and check_password_hash(users.get(username), password):
        return username

@app.route('/')
@auth.login_required
def index():
    return render_template('index.html')
```

Cài thêm: `pip install flask-httpauth`

### 2. Firewall
```bash
# Chỉ cho phép port 80, 443, SSH
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable
```

### 3. Giới hạn IP (trong Nginx)
```nginx
# Chỉ cho phép IP công ty truy cập
location / {
    allow 123.123.123.123;  # IP của bạn
    deny all;

    proxy_pass http://127.0.0.1:5000;
}
```

---

## 📝 Checklist Deploy

- [ ] Chọn phương án deploy
- [ ] Chuẩn bị server/hosting
- [ ] Upload code
- [ ] Cài dependencies (Chrome, Python, etc.)
- [ ] Setup venv và install packages
- [ ] Cấu hình Gunicorn/WSGI
- [ ] Cấu hình Nginx (nếu dùng VPS)
- [ ] Setup systemd service (tự động chạy)
- [ ] Cài SSL certificate
- [ ] Thêm authentication
- [ ] Test đầy đủ chức năng
- [ ] Setup backup cho credentials.json và students_data.json

---

## 💡 Khuyến nghị cuối

**Cho sử dụng nội bộ**: VPS + Nginx + Basic Auth là tối ưu nhất
**Cho test nhanh**: Ngrok là đơn giản nhất
**Cho production**: VPS + Docker + SSL + Authentication
