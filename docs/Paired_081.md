# UAD 0.8.1 • Đọc kích thước và ghép hai mặt anten

## Mở ngay mô hình 1-d

Dùng Python 3.9 x64 trong môi trường ảo đã chạy 0.8.0. Giải nén vào thư mục mới, mở PowerShell tại thư mục chứa main.py.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_paired_layers -v
python main.py
```

Chọn **Nghiên cứu → Mở mô hình dựng lại** và mở **assets/demo/PPEECS_24041_OF/Model_1d/design.json**. Xem lần lượt 2D pattern, 3D stack và Bottom • DGS. Mô hình kèm theo dùng PEC, FR-4, εr 4,3, tanδ 0,025, h 1,6 mm, t 0,035 mm. Giá trị 3,8 GHz là mặc định phần mềm. Chọn tần số theo bài toán thực tế. Không có kết quả mô phỏng kèm theo.

## Đọc lại tài liệu

1. Mở **Nghiên cứu → Extract PDF** và chọn lại PDF gốc. Kết quả cũ không tự chạy lại. Giữ nguyên tệp research/digits.npz đi kèm phần mềm.
2. Vào **Antenna Variants**, chọn mẫu, ảnh kích thước, hình học hoặc mặt sau. Có thể phóng 100%, 200% hoặc 400%. Chọn dòng số đo để đưa nhãn vào vùng xem. Nếu ảnh khác kiểu và chưa ghép được kích thước, tab sẽ liệt kê các hình ứng viên nếu có.
3. Để kiểm tra như ảnh chụp, chọn trang 6 → Math OCR → Khoanh vùng → Số đo trên bản vẽ, bao quanh Hình 11. Chương trình tìm các nhãn có tâm trong vùng theo tọa độ PDF, kể cả nhãn dọc. Kết quả hiện ở thanh thông tin và chọn dòng đầu trong bảng. Không tạo thêm bản ghi trùng. Vùng nhỏ có thể bao riêng một nhãn. Phóng to màn hình không tạo thêm chi tiết cho ảnh nguồn.
4. Trong Antenna Variants chọn **Antenna-1-d → Mở Dimension Mapping** rồi mở cửa sổ tái tạo. Kiểm tra vật liệu do cài đặt chung có thể đã chọn đồng. Chọn PEC để đối chiếu bài báo. Mặt sau không được phủ thêm ground kín. Tùy chọn lật X đảo hướng so với kết quả đã ghép. Nhấn Update preview sau khi chỉnh.
5. **Export model…** lưu JSON, OBJ, ảnh và geometry.bas. **Generate in CST** tạo hình học trong dự án mới. Chỉ dùng một cách dựng trong mỗi dự án. Khi chọn cổng dọc qua nền, điểm trên đường cấp phải có kim loại phía dưới. Kiểm tra mặt tiếp xúc, khe, kích thước, port, lưới, biên và tần số trước khi chạy solver.

## Phạm vi và giới hạn

- OCR nội bộ phân loại chữ số rời bằng mẫu hình chuẩn hóa, có mẫu lấy từ chính bài báo này. Đã thử trên tài liệu này, chưa đánh giá độ chính xác trên bộ bài báo độc lập. Hỗ trợ nhãn mm màu đỏ quanh hình vuông có đường cấp phía dưới. Kích thước Wf của 1-a suy ra từ tổng và văn bản. Với công thức ảnh, bảng ảnh hoặc kiểu chữ khác vẫn nên cài Tesseract với eng, thêm PATH hoặc đặt biến môi trường UAD_TESSERACT trỏ tới tesseract.exe rồi khởi động lại ứng dụng.
- Hình 11 trang 6 cho mặt trên, Hình 10 trang 5 cho DGS. Phần mềm tách vùng kim loại phải, so khớp phần rỗng với biên dạng patch theo hai chiều X. Với bài này cần lật X để cùng hệ tọa độ nhìn từ trên. DGS lấy từ ảnh đã thể hiện phần khoét, không nhân 1,1 lần thứ hai. Các cặp khác có chú thích rõ top/bottom, cùng tỷ lệ khung và cùng hình được ghép theo hướng tác giả trình bày, cần kiểm tra hướng bằng mắt.
- Biên dạng pixel gần đúng và được ghép từ các hình chữ nhật liền kề. Khe nhỏ có thể bị biến dạng. Không khẳng định trùng bản CAD của tác giả. Ảnh bottom_view.png dùng hệ tọa độ mặt trên. Kích thước nền của 1-d là 102,9 × 102,9 mm. Các bản 1-a, 1-b, 1-c dùng ground kín theo mô tả. Hướng dẫn bản 0.8.0 mô tả hạn chế của bản cũ.
