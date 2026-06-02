#!/bin/bash

echo "========================================="
echo "🚀 Starting Tool Tra Cứu Sinh Viên"
echo "========================================="
echo ""

# Kiểm tra venv
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment chưa được tạo!"
    echo "Vui lòng chạy: bash setup.sh"
    exit 1
fi

# Activate venv và chạy app
echo "🔄 Activating virtual environment..."
source venv/bin/activate

echo "🌐 Starting Flask server..."
echo "📍 Truy cập: http://localhost:5000"
echo ""
echo "⏹️  Nhấn Ctrl+C để dừng server"
echo ""

python3 app.py
