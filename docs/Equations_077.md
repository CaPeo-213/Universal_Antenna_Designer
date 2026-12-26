# UAD 0.7.7 • Equation Analysis

## Chạy trên Windows

Dùng môi trường Python 3.9 x64 của bản 0.7.6 hoặc cài theo README. Không cần dịch vụ mạng. Để nhận dạng bảng dạng ảnh hai cột, cài riêng Tesseract OCR có dữ liệu eng. UAD tìm tesseract.exe trên PATH hoặc trong thư mục Tesseract-OCR của Program Files. Tắt mở lại UAD sau khi cài. Thử trong PowerShell bằng lệnh sau.

```powershell
python -c "from research.equation_ocr import executable; print(executable())"
python -m unittest tests.test_equations -v
python main.py
```

Nếu hiện None, đọc lớp văn bản và giải phương trình vẫn hoạt động. Điền giá trị bảng còn thiếu bằng tay. Tesseract chỉ hỗ trợ bảng phù hợp. UAD chưa chuyển mọi công thức dạng ảnh hoặc trang scan sang biểu thức.

## Làm việc với một bài báo

1. Trong Research mở PDF và trích xuất lại. Chọn hình cần dùng trong Geometry. Chuyển tới Equation Analysis. Dùng mũi tên cuộn tab khi cửa sổ hẹp.
2. Chọn biến để xem nguồn. Danh sách phía trên chứa phương trình, bảng OCR và các đoạn dẫn chứng. Bấm **Mở trang gốc** để đối chiếu công thức và chỉ số dưới.
3. Cột **Bài báo** có thể chứa nhiều phương án. **Tính được** là kết quả giải hoặc giá trị lý thuyết từ thư viện. **Đang dùng** ưu tiên giá trị bạn nhập, sau đó đến dữ liệu trích xuất được chọn theo ngữ cảnh, cuối cùng mới dùng kết quả tính. Khi hai số cùng ưu tiên xung đột, nhập giá trị cần dùng. Nếu chuyển cấu hình hãy kiểm tra lại toàn bộ biến.
4. Nhập các giá trị bổ sung, ngăn cách bằng dấu chấm phẩy. Ví dụ `fr=3.6; er=3.66; h=3.54`. Dùng đúng chữ hoa/thường. Chỉ nhập số, không thêm đơn vị. Đơn vị chuẩn là GHz, mm và Ω. **Tính lại** áp dụng toàn bộ ô nhập. **Đặt lại** xóa phần nhập tay.
5. Chọn một dòng có đơn vị mm. **Đưa sang Dimension Mapping** điền giá trị đang dùng vào ô mm. Chọn đúng chi tiết và trục rồi bấm **Apply scale**. Tỷ lệ này áp dụng cho toàn hình. Không dùng chiều rộng một patch để hiệu chuẩn hộp bao của cả mảng. Khi hình không đúng tỷ lệ, giữ kích thước trong bảng để dựng tham số riêng.
6. **Export all…** lưu equations.json cùng ảnh nguồn và extraction.json. Kết quả lưu bao gồm biến nhập tay đã bấm Tính lại. Bản gốc PDF không thay đổi.

## Đọc kết quả

- PDF là biểu thức đọc trực tiếp, chẳng hạn `Lresonance = 2W-W1`. Bộ giải lần theo các biến phụ thuộc và có thể giải ngược nếu chỉ còn một ẩn xuất hiện một lần trong phép toán hỗ trợ. Hỗ trợ cộng, trừ, nhân, chia, lũy thừa giới hạn, sqrt, sin, cos, acos và log. Góc tính theo radian. Không thực thi mã từ PDF.
- Mẫu phân số ghép các ký hiệu cùng vùng của phân số nhiều dòng với mẫu đã biết. Mẫu theo ngữ cảnh dùng số phương trình và câu diễn giải khi ký hiệu trong font PDF bị hỏng. Cần kiểm tra ảnh gốc, đặc biệt là hệ số, dấu và mẫu số.
- UAD dùng mô hình đường truyền patch chữ nhật để ước tính W, hằng số điện môi hiệu dụng eeff, độ dài viền dL và L. Tính lý thuyết này dựa trên chiều rộng lý thuyết. Giá trị W đã tối ưu có thể khác. Với inset feed, công thức suy ra y0 từ L, Z0 và Redge chỉ hợp lệ khi 0 < Z0 < Redge. Không tự giả định điện trở mép.
- Trong bài patch 3,6 GHz, đối chiếu phương trình trang 2 và kích thước tối ưu trang 4. Trong bài MIMO, trang 3 cho W = 12,5 và W1 = 9,5 mm. Nếu thiếu OCR, nhập `W=12.5; W1=9.5`. Biểu thức 2W−W1 cho 15,5 mm. Không tự dùng W1 của biến thể trang 11.
- Giá trị OCR có thể sai, kể cả khi công thức tính được. Khi một ký hiệu có nhiều nghĩa, một biểu thức lồng nhiều phân số, thiếu đơn vị hoặc thiếu thông số, cần kiểm tra thủ công. UAD không giải tổng quát hệ phi tuyến, không xác minh toàn bộ tính đồng nhất thứ nguyên và không chạy CST khi đọc PDF.
