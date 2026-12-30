# UAD v0.4.3 • Yagi-Uda

## Cài trên v0.4.2.1

Đóng UAD và sao lưu mã nguồn. Giải nén ZIP vào thư mục tạm. Gộp nội dung UAD_v0.4.3_Update vào thư mục có main.py, thay các tệp trùng tên. Nếu đã tùy chỉnh config/app_config.yaml, chỉ đổi version thành "0.4.3". Giữ nguyên .venv và các thư viện.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m unittest tests.test_yagi -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Thiết kế

Nhấn Ctrl+L → Yagi-Uda → Open Designer. Trong Open Design JSON, chọn một trong các mẫu demo_yagi_3.json, demo_yagi_5.json, demo_yagi_7.json ở assets/demo. Số trong tên là tổng phần tử. Directors là số thanh dẫn hướng, ít hơn tổng số phần tử hai đơn vị.

![Giao diện Yagi-Uda](Yagi_043.png)

Thanh phản xạ R nằm ở X âm, chấn tử cấp nguồn DE ở X bằng 0 và các thanh dẫn hướng D1…Dn ở X dương. Các thanh tròn song song trục Z, vật liệu PEC hoặc đồng. Màu phân biệt vai trò của từng thanh. Hình 2D phóng riêng khe cấp nguồn, dùng bảng số liệu để đọc kích thước. Không mô hình hóa thanh đỡ, balun hay đường cáp.

| Tham số | Tỉ lệ khởi tạo theo λ₀ | Mẫu 2,45 GHz (mm) |
|---|---:|---:|
| Reflector | 0,51 | 62,406 |
| Driven gồm khe | 0,475 | 58,123 |
| Director | 0,45 | 55,064 |
| R đến DE | 0,20 | 24,473 |
| DE đến D1 | 0,15 | 18,355 |
| Bước giữa các director | 0,20 | 24,473 |

Automatic dùng λ₀ tính bằng mm bằng 299,792458 chia cho tần số GHz. Bán kính và khe nhập riêng. Manual cho phép sửa sáu thông số trên. Các director dùng chung chiều dài và bước. Khoảng cách đo giữa tâm các thanh, phải lớn hơn đường kính. Đổi về Automatic sẽ tính lại các ô kích thước. Hãy lưu JSON trước khi đổi chế độ.

## Kiểm tra CST 2024

- Để chỉ dựng hình, kết nối CST, tạo project trống rồi mở Designer và chọn Generate Geometry in CST. Kiểm tra component UAD_Yagi rồi lưu. Mẫu 5 phần tử có 6 khối trụ vì DE gồm hai nhánh.
- Để mô phỏng, lưu JSON, đóng Designer, kết nối CST, mở Thiết kế → Thiết lập mô phỏng → Open Design JSON. Chọn tên mới khi tạo project. Setup tự tạo hình học, không cần dựng trước.
- Với mẫu mặc định, kiểm tra dải 1,96–2,94 GHz và monitor 2,45 GHz. Port 1 nối (0, 0, −0,5) đến (0, 0, +0,5) mm. Kiểm tra biên, lưới vùng khe và tiếp xúc trước khi chạy solver. Trở kháng tham chiếu 50 Ω không bảo đảm anten đã phối hợp.
- Đọc S11, gain, hiệu suất và đồ thị bức xạ sau mô phỏng. So sánh +X với −X. Hệ số khởi tạo là lựa chọn cho mẫu thử, chưa tối ưu theo băng tần hoặc độ lợi.
