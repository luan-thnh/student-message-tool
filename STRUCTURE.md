# Cấu trúc dự án

```
copy-message/
├── app.py                  # Flask backend chính
├── templates/
│   └── index.html         # Giao diện web
├── requirements.txt       # Python dependencies
├── setup.sh              # Script cài đặt tự động
├── run.sh                # Script chạy ứng dụng
├── README.md             # Hướng dẫn chi tiết
├── .gitignore            # Ignore files
├── credentials.json      # (Tự động tạo) Lưu thông tin đăng nhập
├── students_data.json    # (Tự động tạo) Cache dữ liệu sinh viên
└── venv/                 # (Tự động tạo) Virtual environment
```

## Workflow

### 1. Setup lần đầu
```
bash setup.sh
→ Tạo venv
→ Cài đặt Flask, Selenium
→ Kiểm tra Chrome/Chromium
```

### 2. Chạy ứng dụng
```
bash run.sh
→ Activate venv
→ Start Flask server tại http://localhost:5000
```

### 3. Sử dụng
```
Web Interface
→ Cấu hình email/password (lưu vào credentials.json)
→ Tùy chọn: Sync All (lưu vào students_data.json)
→ Nhập số điện thoại → Tìm kiếm
→ Copy message template
```

## Luồng dữ liệu

### Tìm kiếm sinh viên
1. User nhập số điện thoại
2. Backend kiểm tra cache (`students_data.json`)
3. Nếu có trong cache → Trả về ngay (nhanh)
4. Nếu không có:
   - Selenium login vào QLTS
   - Tìm sinh viên trong danh sách
   - Lấy thông tin từ trang chi tiết
   - Lưu vào cache
   - Trả về kết quả

### Sync All
1. User click "Sync All Data"
2. Selenium login vào QLTS
3. Lấy toàn bộ danh sách sinh viên
4. Duyệt từng sinh viên, lấy chi tiết
5. Lưu tất cả vào `students_data.json`
6. Lần tìm kiếm sau sẽ nhanh hơn nhiều

## API Endpoints

- `GET /` - Trang chủ
- `POST /api/save-credentials` - Lưu thông tin đăng nhập
- `GET /api/get-credentials` - Lấy thông tin đăng nhập đã lưu
- `POST /api/search` - Tìm kiếm sinh viên theo số điện thoại
- `POST /api/sync-all` - Sync toàn bộ dữ liệu

## Công nghệ sử dụng

- **Backend**: Flask (Python web framework)
- **Automation**: Selenium WebDriver (Crawl dữ liệu)
- **Frontend**: HTML, CSS, JavaScript vanilla
- **Storage**: JSON files (credentials, cache)
