# UAD v0.7.8 • Math OCR

## Chuẩn bị Windows

Giải nén vào thư mục riêng và giữ lại dự án cũ. Xem README để cài Python 3.9 x64 và các gói của UAD. Nếu đã chạy v0.7.7, có thể dùng lại môi trường đó.

**Tesseract OCR là chương trình riêng cần cho nhận dạng tự động.** Cài Tesseract với bộ dữ liệu tiếng Anh eng, thêm thư mục chứa tesseract.exe vào PATH hoặc đặt trong thư mục Tesseract-OCR thuộc Program Files. Khởi động lại VS Code sau khi đổi PATH. Gói ZIP không chứa trình cài Tesseract hoặc CST. Có thể kiểm tra từ PowerShell trong thư mục dự án.

```powershell
.\.venv\Scripts\Activate.ps1
python -c "from research.equation_ocr import executable; print(executable())"
python -m unittest tests.test_math_ocr -v
python main.py
```

Nếu lệnh đầu kiểm tra Python trả về None, bộ đọc văn bản PDF vẫn dùng được. Bài thử đọc ảnh thực sẽ được bỏ qua. Tesseract chạy cục bộ. UAD không gửi PDF tới dịch vụ OCR bên ngoài.

## Thử ngay với PDF có công thức dạng ảnh

1. Vào **Nghiên cứu → Extract PDF**, chọn `assets/demo/demo_math_078.pdf`. Cần trích xuất lại nếu dùng tài liệu từ phiên bản cũ.
2. Chọn **Math OCR**. Hai công thức trong PDF thử là ảnh. Với W = 24 mm và W1 = 9 mm, kết quả mong đợi là L = W/2 = 12 mm và D = 2W − W1 = 39 mm. Bản vẽ có nhãn 24.00 và 12.0.
3. Chọn dòng công thức để xem ảnh, chữ đọc thô và biểu thức đề xuất. Sửa ký hiệu nếu cần. Dùng dấu * cho phép nhân, / và ngoặc cho phân số, sqrt cho căn bậc hai. Xác nhận để đưa sang **Equation Analysis**. Nếu thiếu dữ kiện, nhập biến rồi bấm Tính lại. Biểu thức cùng tên đã có sẽ được hỏi trước khi thay thế.
4. Với số đo, chọn đúng mặt anten trong **Geometry** rồi quay lại **Math OCR**. Khung cam định vị nhãn trên hình. Đối chiếu dấu thập phân, nhập lại nếu cần và chọn đơn vị. Chuyển sang **Dimension Mapping** sẽ điền giá trị quy đổi sang mm. Kiểm tra bộ phận và trục rồi mới bấm **Apply scale**. Tỷ lệ áp dụng cho cả hình. Không dùng bề rộng một patch để hiệu chuẩn hộp bao cả mảng.
5. Nếu thiếu nhãn, đặt Page ở thanh trên đến trang cần đọc. Chọn **Khoanh vùng trang hiện tại…**. Lăn chuột phóng to, kéo khung sát một biểu thức hoặc một nhãn. Dùng chế độ số đo dọc theo đúng chiều xoay. Chế độ một số đo chỉ dùng cho số dương, không bao gồm mũi tên hoặc chữ số của nhãn bên cạnh.
6. Dùng **Export all…** trước khi đóng. math_ocr.json lưu trang, tọa độ PDF, ảnh, chữ OCR thô, các cách đọc, kết quả ước tính lúc quét và giá trị đã xác nhận. equations.json chứa kết quả sau khi giải lại. dimensions.json chứa tỷ lệ đã áp dụng. Tọa độ ảnh tính từ góc trái trên, tọa độ PDF theo trang chưa xoay.

## Phạm vi và sai số

- Bộ đọc tự quét công thức đánh số, dải ảnh nhúng, hình được phân loại hình học và một số trang scan. Một số ảnh quá nhỏ, công thức nằm trong văn bản hoặc bị phân loại nhầm có thể cần khoanh vùng.
- Công thức một dòng dùng bộ phân tích biểu thức có giới hạn của UAD. Với phân số xếp tầng và công thức patch, phần mềm dùng thêm hình dạng vạch phân số, mẫu quen thuộc và lớp văn bản khi có. Nhãn OCR + mẫu từ lớp văn bản cho biết ảnh không đủ để giải độc lập. Đây không phải bộ nhận dạng LaTeX tổng quát.
- Nhãn màu đỏ hoặc xanh lam được tách theo kênh màu. Các nhãn 1/3, 2/3, 3/3 là số lần đọc trùng nhau trong ba cách xử lý, không phải xác suất chính xác. Số màu đen được đọc bằng chế độ văn bản rời. Chữ nhỏ, chỉ số dưới, nét giao nhau, đơn vị và dấu phẩy rất dễ nhầm. Trên bản vẽ patch trang 2 đã gặp trường hợp mất dấu thập phân. Đối chiếu ảnh và một kích thước độc lập trước khi dùng.
- Không tự gán một số trần cho W, L hoặc khe. UAD không tự thay đổi tỷ lệ, tạo cổng hay chạy CST trong quá trình OCR. Chạy mô phỏng sau khi kiểm tra mô hình.
