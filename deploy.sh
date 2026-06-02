#!/bin/bash

echo "========================================="
echo "🚀 Deploy Script - Copy Message Tool"
echo "========================================="
echo ""

# Kiểm tra user hiện tại
CURRENT_USER=$(whoami)
DEPLOY_DIR=$(pwd)

echo "📍 Deploy directory: $DEPLOY_DIR"
echo "👤 Current user: $CURRENT_USER"
echo ""

# 1. Cài đặt dependencies hệ thống
echo "📦 Installing system dependencies..."
sudo apt update
sudo apt install -y python3 python3-venv python3-pip nginx chromium-browser chromium-chromedriver

# 2. Setup ứng dụng
echo ""
echo "🔧 Setting up application..."
bash setup.sh

# 3. Cài gunicorn
echo ""
echo "🔧 Installing gunicorn..."
source venv/bin/activate
pip install gunicorn
deactivate

# 4. Tạo systemd service
echo ""
echo "⚙️  Creating systemd service..."

SERVICE_FILE="/etc/systemd/system/copy-message.service"
sudo bash -c "cat > $SERVICE_FILE" <<EOF
[Unit]
Description=Copy Message Tool - Student Lookup Service
After=network.target

[Service]
Type=simple
User=$CURRENT_USER
Group=www-data
WorkingDirectory=$DEPLOY_DIR
Environment="PATH=$DEPLOY_DIR/venv/bin"
ExecStart=$DEPLOY_DIR/venv/bin/gunicorn -w 2 -b 127.0.0.1:5000 --timeout 600 app:app
Restart=always
RestartSec=10

StandardOutput=journal
StandardError=journal
SyslogIdentifier=copy-message

[Install]
WantedBy=multi-user.target
EOF

# 5. Kích hoạt service
echo ""
echo "🔄 Enabling service..."
sudo systemctl daemon-reload
sudo systemctl enable copy-message
sudo systemctl start copy-message

# Kiểm tra status
echo ""
echo "📊 Service status:"
sudo systemctl status copy-message --no-pager

# 6. Cấu hình Nginx
echo ""
read -p "🌐 Bạn có muốn cấu hình Nginx không? (y/n): " SETUP_NGINX

if [ "$SETUP_NGINX" = "y" ]; then
    read -p "📝 Nhập domain hoặc IP của bạn: " DOMAIN

    NGINX_CONF="/etc/nginx/sites-available/copy-message"

    sudo bash -c "cat > $NGINX_CONF" <<EOF
server {
    listen 80;
    server_name $DOMAIN;

    client_max_body_size 10M;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;

        proxy_read_timeout 600s;
        proxy_connect_timeout 600s;
        proxy_send_timeout 600s;
    }

    access_log /var/log/nginx/copy-message-access.log;
    error_log /var/log/nginx/copy-message-error.log;
}
EOF

    # Enable site
    sudo ln -sf $NGINX_CONF /etc/nginx/sites-enabled/

    # Test nginx config
    sudo nginx -t

    if [ $? -eq 0 ]; then
        sudo systemctl restart nginx
        echo "✅ Nginx configured successfully!"
    else
        echo "❌ Nginx configuration error. Please check."
    fi
fi

# 7. Cấu hình Firewall (optional)
echo ""
read -p "🔒 Bạn có muốn cấu hình UFW firewall không? (y/n): " SETUP_UFW

if [ "$SETUP_UFW" = "y" ]; then
    sudo ufw allow 22
    sudo ufw allow 80
    sudo ufw allow 443
    sudo ufw --force enable
    echo "✅ Firewall configured!"
fi

# 8. SSL Setup (optional)
echo ""
read -p "🔐 Bạn có muốn cài đặt SSL (Let's Encrypt) không? (y/n): " SETUP_SSL

if [ "$SETUP_SSL" = "y" ]; then
    read -p "📝 Nhập email của bạn: " EMAIL
    read -p "📝 Nhập domain của bạn: " SSL_DOMAIN

    sudo apt install -y certbot python3-certbot-nginx
    sudo certbot --nginx -d $SSL_DOMAIN --email $EMAIL --agree-tos --non-interactive

    echo "✅ SSL configured!"
fi

# Kết thúc
echo ""
echo "========================================="
echo "✅ Deploy hoàn tất!"
echo "========================================="
echo ""
echo "📋 Thông tin:"
echo "  - Service: copy-message.service"
echo "  - Status: sudo systemctl status copy-message"
echo "  - Logs: sudo journalctl -u copy-message -f"
echo "  - Restart: sudo systemctl restart copy-message"
echo ""

if [ "$SETUP_NGINX" = "y" ]; then
    echo "🌐 Truy cập:"
    if [ "$SETUP_SSL" = "y" ]; then
        echo "  https://$SSL_DOMAIN"
    else
        echo "  http://$DOMAIN"
    fi
else
    echo "🌐 Truy cập: http://localhost:5000"
fi

echo ""
echo "⚠️  Nhớ cấu hình đăng nhập trên web interface!"
echo ""
