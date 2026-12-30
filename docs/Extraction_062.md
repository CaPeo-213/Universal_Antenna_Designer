# UAD v0.6.2 · Text, Table & Figure Extraction

## Nâng cấp từ v0.6.1 trên Windows x64

1. Tắt UAD và sao lưu mã nguồn hiện tại. Nếu bạn tự sửa Dashboard hoặc Library, so sánh các file đã sửa trước khi chép đè.
2. Chép toàn bộ **nội dung bên trong** UAD_v0.6.2_Update vào D:\Universal_Antenna_Designer, giữ cấu trúc thư mục và chọn Replace. Gói này cần bản v0.6.1 có sẵn. Giữ nguyên .venv, projects, tài liệu và cơ sở dữ liệu hiện tại.
3. Chạy PowerShell với Python 3.9.13 của dự án.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m pip install "PyMuPDF==1.26.5"
.\.venv\Scripts\python.exe -m tools.check_environment
.\.venv\Scripts\python.exe -m unittest tests.test_extraction -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

Nếu thiếu các gói cũ, dùng cùng Python chạy `-m pip install -r requirements.txt`. PyMuPDF có giấy phép AGPL hoặc thương mại. Kiểm tra [thông tin giấy phép](https://pypi.org/project/PyMuPDF/1.26.5/) trước khi phân phối ứng dụng.

## Thử ngay

- Chọn Nghiên cứu → Open PDF… → assets/demo/demo_research.pdf. Khi tab PDF đang mở, nhấn Nghiên cứu → Extract PDF. Hoặc vào Paper Library, chọn một bài rồi nhấn Extract PDF. Khi đang ở Overview, lệnh mở hộp chọn file.
- Kiểm tra tổng 3 trang, 3 bảng và 3 hình. Ở trang 1, bảng phải có Feed width bằng 3 mm. Tab Figures hiển thị hình vector đã chuyển sang PNG cùng chú thích Fig. 1.
- Dùng nút ‹ và › để chuyển trang. Source PDF mở trang tương ứng. Chọn lại tab Extract để tiếp tục. Sections & equations liệt kê dòng tiêu đề, chú thích và biểu thức nghi vấn trên trang.
- Nhấn Export all… rồi chọn thư mục cha. Xuất lại tạo thư mục có hậu tố _1, _2. **Đóng tab sẽ xóa kết quả tạm**. Nếu đã hủy hoặc PDF thay đổi, đóng tab rồi chạy lại. Không cần kết nối CST.

![Xem hình từ bài mẫu](Extraction_062.png)

## Dữ liệu đầu ra

| Tệp | Nội dung |
| --- | --- |
| text.txt | Toàn văn UTF-8, ngăn theo trang |
| extraction.json | Tên PDF, SHA-256, danh sách pages, khối chữ, bảng, hình, chú thích, cảnh báo và đường dẫn tương đối |
| p0001_table_01.csv | Bảng thứ nhất trang 1, UTF-8 BOM. Ô có nguy cơ kích hoạt công thức được thêm dấu nháy đơn. JSON giữ nguyên giá trị |
| p0001_figure_01.png | Hình thứ nhất trang 1, cắt từ trang đã render |

Trang bắt đầu từ 1. bbox là [x0, y0, x1, y1] tính bằng point từ góc trái trên của trang chưa xoay. rotation ghi góc hiển thị gốc. CLI dùng cùng bộ xử lý và yêu cầu thư mục đích chưa tồn tại.

```powershell
.\.venv\Scripts\python.exe -m research.extract assets\demo\demo_research.pdf exports\demo_062
```

## Giới hạn

Xử lý cục bộ. Nhận dạng bảng theo đường kẻ hoặc ít nhất ba hàng căn cột có số. Cụm nét vector và ảnh raster được cắt theo vùng. Phân loại Geometry và Results dựa vào từ khóa chú thích gần nhất. Có thể bỏ sót nhãn ngoài vùng, đọc sai thứ tự văn bản nhiều cột, tách một hình thành nhiều phần hoặc gộp bảng. Tối đa 50 hình mỗi trang, bỏ qua phân cụm khi quá 2.500 đường vẽ. PDF scan thiếu lớp chữ cần OCR bên ngoài. Bộ dò chỉ đánh dấu dòng giống phương trình, chưa chuyển sang LaTeX hay dựng mô hình CST. Xác minh kích thước và đơn vị trên PDF gốc trước khi dùng. PDF yêu cầu mật khẩu hoặc cấm sao chép bị từ chối.
