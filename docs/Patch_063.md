# UAD v0.6.3 · Từ PDF đến bản nháp Patch chữ nhật

Gói tích lũy cho UAD 0.6.1 và 0.6.2. Không cần Antenna Magus.

1. Đóng UAD, sao lưu thư mục hiện tại. Chép nội dung trong UAD_v0.6.3_Update vào D:\Universal_Antenna_Designer, cùng cấp main.py. So sánh trước khi ghi đè nếu đã tự sửa mã.
2. Chạy PowerShell tại thư mục có main.py.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_paper_parameters.py" -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_extraction.py" -v
.\.venv\Scripts\python.exe main.py
```

Kiểm tra tests/test_extraction.py và tests/test_paper_parameters.py đều có ngay trong thư mục tests nếu gặp lỗi import hoặc 0 tests.

3. Mở Nghiên cứu → Open PDF → Extract PDF. Chờ xử lý xong, nhấn Patch parameters… Chọn dòng để xem văn bản gốc, nhấp đúp để điền giá trị. Số trang tính từ 1. Đối chiếu PDF, nhất là khi nhiều băng tần hoặc nhiều vật liệu. Có thể nhập tay tất cả các ô.
4. Thử lần lượt 3.8, 4.3, 0.02, 1.6, 0.035. Chọn Preview and save draft… Kỳ vọng W ≈ 24.23 mm và L ≈ 18.55 mm. Chọn tên JSON mới. Ctrl+L → Rectangular Patch → Open Designer → Open Design JSON. Kiểm tra vật liệu, kích thước, port, biên và monitor trước khi chạy CST.
5. Nhận dạng theo mẫu trên từng dòng chữ và từng hàng bảng. Ví dụ f0=3800 MHz, εr=4.3, tanδ=0.02, h=1.6 mm, copper thickness=35 µm. Dùng GHz hoặc MHz cho tần số, mm, cm, µm, um hoặc mil cho độ dày. Đơn vị ở hàng khác có thể bị bỏ qua. Ký hiệu h có thể mang nghĩa khác. Không có OCR hay mô hình AI. Các dòng trùng có thể đến từ cả bảng và văn bản. Thông tin trang nguồn chỉ hiển thị khi xem xét. JSON lưu đầu vào và hình học do UAD tính lại, không tái tạo khe, mảng hay hình học riêng của bài báo. Không chạy solver hoặc tối ưu tự động.
