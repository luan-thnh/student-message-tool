# 🪟 Hướng dẫn cài đặt trên Windows

## 📋 Yêu cầu

- Windows 10/11
- Python 3.8+ (tải từ https://www.python.org/downloads/)
- Google Chrome (tải từ https://www.google.com/chrome/)

---

## 🚀 Cài đặt nhanh (3 bước)

### Bước 1: Tải Python
1. Vào https://www.python.org/downloads/
2. Tải bản Python mới nhất
3. **QUAN TRỌNG**: Khi cài đặt, nhớ check ☑️ "Add Python to PATH"

### Bước 2: Tải Chrome
1. Vào https://www.google.com/chrome/
2. Tải và cài đặt Chrome

### Bước 3: Setup tool
```cmd
# Mở Command Prompt (cmd)
cd C:\path\to\copy-message

# Chạy setup
setup.bat

# Chạy ứng dụng
run.bat
```

Mở trình duyệt: http://localhost:5000

---

## 🔧 Cài đặt thủ công

### 1. Kiểm tra Python
```cmd
python --version
```

Nếu báo lỗi "command not found":
- Cài Python từ https://www.python.org/downloads/
- Nhớ check "Add Python to PATH"
- Khởi động lại Command Prompt

### 2. Tạo Virtual Environment
```cmd
cd C:\path\to\copy-message
python -m venv venv
```

### 3. Activate venv
```cmd
venv\Scripts\activate.bat
```

Bạn sẽ thấy `(venv)` xuất hiện trước dòng lệnh.

### 4. Cài packages
```cmd
pip install -r requirements.txt
```

### 5. Chạy ứng dụng
```cmd
python app.py
```

Mở trình duyệt: http://localhost:5000

---

## 🐛 Xử lý lỗi thường gặp

### Lỗi: "python is not recognized"
**Nguyên nhân**: Python chưa được thêm vào PATH

**Giải pháp**:
1. Tìm Python trong máy (thường ở `C:\Users\YourName\AppData\Local\Programs\Python\`)
2. Thêm vào PATH:
   - Right-click "This PC" → Properties
   - Advanced system settings → Environment Variables
   - Trong System Variables, chọn "Path" → Edit
   - Add đường dẫn Python (VD: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\`)
   - Add thêm Scripts folder (VD: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\Scripts\`)
3. Khởi động lại Command Prompt

### Lỗi: "pip is not recognized"
```cmd
python -m pip install --upgrade pip
```

### Lỗi: "Access Denied" khi cài packages
**Chạy Command Prompt as Administrator**:
1. Tìm "cmd" trong Start Menu
2. Right-click → "Run as administrator"
3. Chạy lại setup.bat

### Lỗi: Chrome/ChromeDriver
**Giải pháp**: Cài Google Chrome từ https://www.google.com/chrome/

### Lỗi: "activate.bat not found"
**Nguyên nhân**: Venv chưa được tạo

**Giải pháp**:
```cmd
python -m venv venv
```

---

## 📁 Cấu trúc thư mục

```
copy-message\
├── venv\                    (tự động tạo)
├── templates\
│   └── index.html
├── app.py
├── setup.bat               ⬅️ Chạy file này trước
├── run.bat                 ⬅️ Chạy file này để start
├── requirements.txt
├── credentials.json        (tự động tạo)
└── students_data.json      (tự động tạo)
```

---

## 🎯 Sử dụng

### Lần đầu tiên:
1. Chạy `setup.bat`
2. Chạy `run.bat`
3. Mở trình duyệt: http://localhost:5000
4. Cấu hình email/password QLTS
5. Click "Sync All Data"
6. Bắt đầu tìm kiếm sinh viên

### Lần sau:
- Chỉ cần chạy `run.bat`

---

## 🛑 Dừng ứng dụng

Trong Command Prompt đang chạy app:
- Nhấn `Ctrl + C`
- Gõ `Y` và Enter

---

## 💡 Tips cho Windows

### Tạo shortcut trên Desktop:
1. Right-click trên `run.bat`
2. Send to → Desktop (create shortcut)
3. Double-click shortcut để chạy

### Chạy trong background:
```cmd
start /B run.bat
```

### Mở thư mục nhanh trong cmd:
1. Mở thư mục copy-message trong File Explorer
2. Gõ `cmd` vào address bar
3. Enter

---

## 🔒 Bảo mật

**Lưu ý**:
- File `credentials.json` chứa password QLTS
- Không share folder này cho người khác
- Không commit lên GitHub nếu có credentials

---

## 📞 Hỗ trợ

Nếu gặp vấn đề:
1. Kiểm tra Python đã cài chưa: `python --version`
2. Kiểm tra Chrome đã cài chưa
3. Thử chạy lại `setup.bat`
4. Xem file README.md để biết thêm chi tiết

---

## 🌐 Deploy lên web

Windows không thể deploy trực tiếp, nhưng có thể:
1. **Ngrok** (test nhanh):
   ```cmd
   # Tải ngrok từ https://ngrok.com/download
   ngrok.exe http 5000
   ```

2. **Upload lên VPS Linux** để deploy production
   - Xem file DEPLOY.md
   - Xem file DEPLOY_FREE.md

---

**Chúc bạn sử dụng tool hiệu quả! 🎉**
