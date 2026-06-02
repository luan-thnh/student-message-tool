#!/bin/bash

echo "========================================="
echo "Tool Tra Cứu Sinh Viên - ĐH Đông Á"
echo "Setup Script"
echo "========================================="
echo ""

# Kiểm tra Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 chưa được cài đặt!"
    echo "Vui lòng cài đặt: sudo apt-get install python3 python3-venv"
    exit 1
fi

echo "✅ Python3: $(python3 --version)"

# Tạo virtual environment
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Đang tạo virtual environment..."
    python3 -m venv venv

    if [ $? -ne 0 ]; then
        echo "❌ Không thể tạo venv. Cài đặt python3-venv:"
        echo "   sudo apt-get install python3-venv"
        exit 1
    fi

    echo "✅ Đã tạo venv"
else
    echo "✅ Virtual environment đã tồn tại"
fi

# Activate venv và cài đặt packages
echo ""
echo "📦 Đang cài đặt Python packages..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Cài đặt packages thất bại"
    exit 1
fi

echo "✅ Đã cài đặt packages"

# Kiểm tra Chrome/Chromium
echo ""
if command -v google-chrome &> /dev/null; then
    echo "✅ Chrome: $(google-chrome --version)"
elif command -v chromium-browser &> /dev/null; then
    echo "✅ Chromium: $(chromium-browser --version)"
else
    echo "⚠️  Chrome/Chromium chưa được cài đặt!"
    echo "Vui lòng cài đặt một trong hai:"
    echo "  - Chrome: wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo dpkg -i google-chrome-stable_current_amd64.deb"
    echo "  - Chromium: sudo apt-get install chromium-browser chromium-chromedriver"
fi

deactivate

echo ""
echo "========================================="
echo "✅ Setup hoàn tất!"
echo "========================================="
echo ""
echo "Để chạy ứng dụng:"
echo "  bash run.sh"
echo ""
