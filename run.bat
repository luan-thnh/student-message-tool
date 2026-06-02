@echo off
chcp 65001 >nul
echo =========================================
echo 🚀 Starting Tool Tra Cứu Sinh Viên
echo =========================================
echo.

:: Kiểm tra venv
if not exist "venv" (
    echo ❌ Virtual environment chưa được tạo!
    echo Vui lòng chạy: setup.bat
    pause
    exit /b 1
)

:: Activate venv và chạy app
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

echo 🌐 Starting Flask server...
echo 📍 Truy cập: http://localhost:5000
echo.
echo ⏹️  Nhấn Ctrl+C để dừng server
echo.

python app.py
