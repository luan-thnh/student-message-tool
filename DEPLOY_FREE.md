# 🆓 Deploy lên các nền tảng FREE

## ⚠️ LƯU Ý QUAN TRỌNG

Tool này sử dụng **Selenium với Chrome/Chromium** nên:
- ❌ **Vercel, Netlify** - KHÔNG hỗ trợ (chỉ cho static sites/serverless functions)
- ❌ **GitHub Pages** - KHÔNG hỗ trợ (chỉ static HTML)
- ⚠️ **Heroku Free tier** - Đã ngừng (phải trả phí từ $7/tháng)
- ✅ **Render Free** - Có thể dùng (có giới hạn)
- ✅ **Railway Free** - Có thể dùng (có giới hạn)
- ✅ **Fly.io Free** - Có thể dùng (có giới hạn)
- ✅ **Oracle Cloud Free Tier** - Tốt nhất (free vĩnh viễn)

---

## 🚀 Phương án 1: Render.com (Đơn giản nhất)

### Giới hạn Free Tier:
- 750 giờ/tháng
- Sleep sau 15 phút không hoạt động
- 512MB RAM

### Bước triển khai:

#### 1. Chuẩn bị code
Thêm file `render.yaml`:
```yaml
services:
  - type: web
    name: copy-message-tool
    env: python
    buildCommand: |
      apt-get update
      apt-get install -y chromium chromium-driver
      pip install -r requirements.txt
    startCommand: gunicorn -w 2 -b 0.0.0.0:$PORT --timeout 600 app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

#### 2. Push lên GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

#### 3. Deploy trên Render
1. Đăng ký tại https://render.com
2. Click "New +" → "Web Service"
3. Connect GitHub repository
4. Render sẽ tự động detect và deploy
5. Đợi 5-10 phút

### ✅ URL: `https://your-app-name.onrender.com`

---

## 🚂 Phương án 2: Railway.app

### Giới hạn Free Tier:
- $5 credit/tháng (khoảng 500 giờ)
- Cần thẻ tín dụng để verify (không charge)

### Bước triển khai:

#### 1. Thêm `railway.json`
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "numReplicas": 1,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

#### 2. Deploy
```bash
# Cài Railway CLI
npm i -g @railway/cli

# Login
railway login

# Init project
railway init

# Deploy
railway up
```

### ✅ URL: `https://your-app.railway.app`

---

## ✈️ Phương án 3: Fly.io

### Giới hạn Free Tier:
- 3 VMs shared-cpu-1x 256MB RAM
- 160GB bandwidth/tháng

### Bước triển khai:

#### 1. Cài Fly CLI
```bash
curl -L https://fly.io/install.sh | sh
```

#### 2. Login và launch
```bash
fly auth login
fly launch
```

#### 3. Chỉnh `fly.toml`
```toml
app = "your-app-name"

[build]
  dockerfile = "Dockerfile"

[env]
  PORT = "8080"

[[services]]
  http_checks = []
  internal_port = 8080
  protocol = "tcp"

  [[services.ports]]
    handlers = ["http"]
    port = 80

  [[services.ports]]
    handlers = ["tls", "http"]
    port = 443
```

#### 4. Deploy
```bash
fly deploy
```

### ✅ URL: `https://your-app-name.fly.dev`

---

## 🌟 Phương án 4: Oracle Cloud Free Tier (KHUYẾN NGHỊ)

### Giới hạn Free Tier:
- ✅ **FREE VĨNH VIỄN** (không có thời hạn)
- 2 AMD VM với 1GB RAM mỗi cái
- 4 ARM VM với 24GB RAM tổng cộng
- 200GB storage

### Bước triển khai:

#### 1. Tạo tài khoản Oracle Cloud
- Đăng ký tại: https://cloud.oracle.com/free
- Cần thẻ tín dụng để verify (không charge cho Free Tier)

#### 2. Tạo VM Instance
1. Compute → Instances → Create Instance
2. Chọn Ubuntu 22.04
3. Shape: VM.Standard.E2.1.Micro (Always Free)
4. Download SSH key

#### 3. SSH vào VM và deploy
```bash
ssh -i your-key.pem ubuntu@vm-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Clone code
git clone <your-repo> copy-message
cd copy-message

# Chạy deploy script
bash deploy.sh
```

#### 4. Mở port trong Oracle Cloud
1. Networking → Virtual Cloud Networks
2. Chọn VCN → Security Lists → Default Security List
3. Add Ingress Rule:
   - Source: 0.0.0.0/0
   - Destination Port: 80, 443

### ✅ URL: `http://your-vm-ip` hoặc domain của bạn

---

## 🐳 Phương án 5: Google Cloud Run (Có giới hạn)

### Giới hạn Free Tier:
- 2 triệu requests/tháng
- 360,000 GB-seconds/tháng
- ⚠️ Selenium có thể nặng, dễ vượt quota

### Bước triển khai:

#### 1. Cài Google Cloud SDK
```bash
curl https://sdk.cloud.google.com | bash
gcloud init
```

#### 2. Build và push Docker image
```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/copy-message
```

#### 3. Deploy lên Cloud Run
```bash
gcloud run deploy copy-message \
  --image gcr.io/YOUR_PROJECT_ID/copy-message \
  --platform managed \
  --region asia-southeast1 \
  --memory 1Gi \
  --timeout 600
```

### ✅ URL: `https://copy-message-xxxxx-xx.a.run.app`

---

## 📊 So sánh các nền tảng FREE

| Nền tảng | RAM | Sleep? | Khó | Khuyến nghị |
|----------|-----|--------|-----|-------------|
| Render | 512MB | Có | Dễ | ⭐⭐⭐ |
| Railway | Đủ | Không | Dễ | ⭐⭐⭐⭐ |
| Fly.io | 256MB | Không | TB | ⭐⭐⭐ |
| Oracle Cloud | 1GB | Không | Khó | ⭐⭐⭐⭐⭐ |
| Cloud Run | 1GB | Có | TB | ⭐⭐ |

---

## 💡 LỜI KHUYÊN

### Cho người mới:
1. **Render.com** - Đơn giản nhất, chấp nhận được sleep
2. **Railway** - Tốt hơn Render, không sleep

### Cho người có kinh nghiệm:
1. **Oracle Cloud** - Free vĩnh viễn, full control
2. **Fly.io** - Nhanh, ổn định

### Lưu ý về Sleep:
- Render/Cloud Run sẽ sleep sau 15 phút không dùng
- Lần đầu truy cập sau khi sleep mất 30-60s để wake up
- Sync All sẽ mất nhiều thời gian hơn do phải wake up

---

## 🔧 FILE CẦN TẠO THÊM

### render.yaml (cho Render)
```yaml
services:
  - type: web
    name: copy-message-tool
    env: python
    buildCommand: |
      apt-get update
      apt-get install -y chromium chromium-driver
      pip install -r requirements.txt
    startCommand: gunicorn -w 2 -b 0.0.0.0:$PORT --timeout 600 app:app
```

### railway.json (cho Railway)
```json
{
  "build": {
    "builder": "NIXPACKS"
  }
}
```

---

## ⚠️ VẤN ĐỀ VỚI FREE TIERS

### RAM không đủ:
- Chrome headless cần ~200-300MB RAM
- App Python cần ~100-200MB RAM
- Tổng cần tối thiểu 512MB

### Timeout:
- Sync All có thể mất >5 phút
- Một số platform giới hạn timeout ở 60s
- Cần tăng timeout lên 600s

### Solution:
- Dùng Oracle Cloud Free (1GB RAM, không giới hạn timeout)
- Hoặc chạy local + Ngrok cho test
