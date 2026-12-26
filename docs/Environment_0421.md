# UAD v0.4.2.1 cho Windows x64 và Python 3.9.13

## Cập nhật từ v0.4.2

Lưu công việc, đóng UAD và sao lưu mã nguồn, cấu hình. Trong PowerShell tại thư mục dự án, có thể lưu danh sách gói cũ bằng ` .\.venv\Scripts\python.exe -m pip freeze > packages-before-421.txt` nếu chưa có tệp cùng tên.

Giải nén vào thư mục tạm. Sao chép nội dung bên trong UAD_v0.4.2.1_Update vào thư mục chứa main.py, gộp thư mục và thay tệp trùng tên. Nếu đã tùy chỉnh config/app_config.yaml, giữ tệp của bạn và chỉ sửa version thành "0.4.2.1". Giữ lại các gói riêng của CST trong .venv.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tools.check_environment
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

Chạy từng lệnh và xử lý lỗi trước khi tiếp tục. Công cụ kiểm tra phiên bản, pip check và import các thư viện. Nếu pip check báo xung đột, giữ lại log và kiểm tra đúng đường dẫn Python trong .venv. Không cần cài gói docx riêng vì python-docx cung cấp module docx.

## Kiểm tra sau cập nhật

- Kỳ vọng 140 test OK. Để kiểm tra riêng phần mới, chạy python -m unittest tests.test_stability -v trong .venv.
- Test Windows mặc định dùng nền tảng windows. Nếu chủ động dùng offscreen, bộ test lấy phông chữ từ Matplotlib khi QT_QPA_FONTDIR chưa được đặt. Nếu vẫn thấy QFontDatabase, kiểm tra Get-ChildItem Env:QT* và đường dẫn phông chữ. Nếu không cần biến tùy chỉnh, mở PowerShell mới với cấu hình mặc định.
- Trong test, Project Tree không theo dõi thư mục tạm. Cửa sổ được giải phóng trước khi dọn thư mục. Khi chạy main.py, thử tạo một thư mục trong workspace bằng Explorer và kiểm tra Project Tree tự cập nhật. Nếu còn QFileSystemWatcher, ghi lại đường dẫn và tên test.
- Nhấn Ctrl+L, chọn mẫu, nhấn Open Designer hoặc nhấp đúp. Kiểm tra cả ba họ anten, mở lại JSON và xem hình học. Quick Rectangular Test ở VBA, cần có dự án CST đang mở.
- Kiểm tra Detect API, Connect CST và tạo hình học trong dự án thử mới. Dùng tên riêng khi lưu. Nếu cần quay lại, phục hồi mã nguồn và cấu hình đã sao lưu rồi khôi phục các phiên bản gói trước đó.
