# 🚀 Quick Start Guide

## Cài đặt nhanh (3 bước)

### 1. Setup
```bash
bash setup.sh
```

### 2. Chạy
```bash
bash run.sh
```

### 3. Mở trình duyệt
```
http://localhost:5000
```

---

## Sử dụng lần đầu

### Bước 1: Cấu hình đăng nhập
1. Click "Cấu hình đăng nhập"
2. Nhập email + password hệ thống QLTS
3. Click "💾 Lưu thông tin đăng nhập"

### Bước 2: Sync dữ liệu (Khuyến nghị)
1. Click "🔄 Sync All Data"
2. Đợi vài phút (tùy số lượng sinh viên)
3. Dữ liệu được lưu vào cache → Tìm kiếm nhanh hơn nhiều

### Bước 3: Tìm kiếm và Copy
1. Nhập số điện thoại
2. Click "🔍 Tìm kiếm" (hoặc Enter)
3. Xem message template
4. Click "📋 Copy"
5. Paste vào Zalo/chat

---

## Tips

✅ **Nên sync dữ liệu trước** để tìm kiếm nhanh hơn

✅ **Dữ liệu từ cache** sẽ có badge màu xanh "Từ cache"

✅ **Dữ liệu live** (chưa có trong cache) sẽ có badge màu vàng "Live data"

✅ **Nhấn Enter** trong ô số điện thoại để tìm kiếm nhanh

---

## Troubleshooting

### Lỗi: "Virtual environment chưa được tạo"
→ Chạy: `bash setup.sh`

### Lỗi: "Đăng nhập thất bại"
→ Kiểm tra lại email/password trong "Cấu hình đăng nhập"

### Lỗi: Chrome/Chromium
→ Cài đặt: `sudo apt-get install chromium-browser chromium-chromedriver`

### Sync All chạy lâu
→ Bình thường, chỉ chạy 1 lần. Sau đó tìm kiếm rất nhanh từ cache.
