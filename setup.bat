@echo off
chcp 65001 >nul
echo =========================================
echo Tool Tra Cứu Sinh Viên - ĐH Đông Á
echo Setup Script for Windows
echo =========================================
echo.

:: Kiểm tra Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python chưa được cài đặt!
    echo Vui lòng tải và cài Python từ: https://www.python.org/downloads/
    echo Nhớ check "Add Python to PATH" khi cài đặt
    pause
    exit /b 1
)

echo ✅ Python:
python --version

:: Tạo virtual environment
if not exist "venv" (
    echo.
    echo 📦 Đang tạo virtual environment...
    python -m venv venv

    if errorlevel 1 (
        echo ❌ Không thể tạo venv
        echo Thử chạy: python -m pip install --upgrade pip
        pause
        exit /b 1
    )

    echo ✅ Đã tạo venv
) else (
    echo ✅ Virtual environment đã tồn tại
)

:: Activate venv và cài đặt packages
echo.
echo 📦 Đang cài đặt Python packages...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Cài đặt packages thất bại
    pause
    exit /b 1
)

echo ✅ Đã cài đặt packages

:: Kiểm tra Chrome
echo.
where chrome >nul 2>&1
if errorlevel 1 (
    where chrome.exe >nul 2>&1
    if errorlevel 1 (
        echo ⚠️  Chrome chưa được cài đặt!
        echo Vui lòng tải Chrome từ: https://www.google.com/chrome/
        echo Tool sẽ sử dụng Chrome để crawl dữ liệu
    ) else (
        echo ✅ Chrome đã được cài đặt
    )
) else (
    echo ✅ Chrome đã được cài đặt
)

call deactivate

echo.
echo =========================================
echo ✅ Setup hoàn tất!
echo =========================================
echo.
echo Để chạy ứng dụng:
echo   run.bat
echo.
pause
