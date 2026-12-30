# UAD 0.6.6 • Nhận dạng hình học từ hình trong PDF

## Thử nhanh

1. Cài các gói theo README.md trong thư mục có main.py. Phiên bản này khai báo trực tiếp Pillow để xử lý ảnh.
2. Mở Nghiên cứu → Open PDF… và chọn assets/demo/demo_geometry.pdf. Nhấn Extract PDF và chờ xử lý xong. Có thể chọn một bài trong Paper Library và dùng Extract PDF.
3. Trong tab Geometry, danh sách ở trên chọn hình của toàn tài liệu, độc lập với ô Page ở thanh công cụ. Xem Boundaries (đường biên và số ID), Original (ảnh cắt gốc) và Region mask (ảnh phân vùng).
4. Đối chiếu ID với bảng bên phải. W × H là chiều rộng và chiều cao khung bao theo trục ảnh, tính bằng pixel trên ảnh phân tích. Nhấn Open PDF page để xem trang nguồn và kiểm tra chú thích.
5. Nhấn Export all… và chọn thư mục cha trước khi đóng tab. Các ảnh cắt và tệp phân tích tạm thời sẽ bị xóa khi đóng tab.

| Trang mẫu | Loại hình | Kết quả mong đợi |
|---|---|---|
| 1 | Bản vẽ vector | Board, Patch chữ nhật, Feed bên trái, 2 Slot |
| 2 | Ảnh đen trắng | Patch tròn, Feed dọc |
| 3 | Bản vẽ vector có chú thích Ground | Ground và 1 Slot |

Với assets/demo/demo_research.pdf, ba hình có lần lượt 9, 25 và 5 vùng kín. Đây là phép đếm vùng ảnh. Kết luận về họ fractal cần đối chiếu với tab Antenna Type và nội dung bài.

## Phạm vi và giới hạn

UAD xử lý ngoại tuyến. Hình vector được render thành ảnh trước khi phân tích. Bộ quy tắc tìm nền theo màu ở mép, tách vùng liên thông, kiểm tra hình dạng và phần kéo dài hẹp, sau đó đếm vùng kín bên trong. Các dạng gợi ý gồm chữ nhật, vuông, tròn, elip, tam giác, biên dạng khác và cặp dải thẳng giống lưỡng cực.

- Candidate là giả thuyết hình học. Board là vùng màu bao quanh, có thể là nền minh họa. Ground cần chú thích phù hợp. Một vùng kín có thể là chữ hoặc ký hiệu. Feed chỉ mô tả dải hẹp, chưa xác định port điện.
- Review yêu cầu xem lại hình gốc khi thiếu tương phản, có nhiều khối tương đương hoặc không tách được biên. Skipped áp dụng cho hình bị phân loại Results theo chú thích. Có thể bỏ sót hình nếu bước trích xuất không tách được ảnh khỏi trang.
- Tốt nhất với hình phẳng, tương phản cao, trục ngang hoặc dọc. Ảnh chụp, hình phối cảnh, mảng nhiều phần tử, lớp chồng, đường kích thước, khe mở và nét quá mảnh có thể gây sai lệch. Ảnh quét toàn trang được xử lý như một ảnh duy nhất. Không OCR.
- Cạnh dài nhất của ảnh phân tích tối đa 800 px. Mỗi hình báo cáo tối đa 40 vùng kín lớn nhất sau lọc nhiễu. Không suy ra chiều dài thực, vật liệu hay kết nối điện từ tỷ lệ ảnh. Chưa dựng lại mô hình CST tự động.

## Định dạng xuất

- geometry.json chứa tên PDF, SHA-256, danh sách figures với page, figure (bắt đầu từ 1), method, caption, status, label, notes, source, overlay và mask. extraction.json chứa cùng dữ liệu trong trường geometry.
- Mỗi phần tử parts có id, role, shape, basis, box, normalized và pdf_box. Thứ tự tọa độ là [trái, trên, phải, dưới]. Gốc ở góc trên trái. Biên phải và dưới không tính vào vùng. box tính bằng pixel trên ảnh analysis_size_px. normalized trong khoảng 0 đến 1 so với ảnh cắt. pdf_box xấp xỉ theo point trên trang PDF chưa xoay. Không dùng đơn vị point của bản in làm kích thước chế tạo.
- *_geometry.png hiển thị đường biên kèm ID. *_mask.png là ảnh PNG bảng màu. Giá trị chỉ mục 0 là nền ngoài, các giá trị còn lại trùng với id trong parts. Đọc bằng Pillow ở chế độ P, giữ nguyên chỉ mục, không chuyển sang RGB khi cần trích mặt nạ.
- Hình Review hoặc Skipped chỉ có ảnh gốc. Khi dùng thư mục xuất của nhiều bài, luôn đối chiếu SHA-256 và số trang trước khi dùng kết quả.

## Kiểm thử từ PowerShell

Chạy tại thư mục chứa main.py. Thư mục đầu ra phải chưa tồn tại.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_pdf_geometry -v
.\.venv\Scripts\python.exe -m research.extract assets/demo/demo_geometry.pdf exports/demo_066
Get-Content -Encoding UTF8 exports/demo_066/geometry.json
```
