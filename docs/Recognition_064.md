# UAD 0.6.4 • Nhận dạng loại anten từ PDF

## Thử nhanh

1. Chọn Nghiên cứu → Open PDF và mở assets/demo/demo_research.pdf.
2. Chọn Extract PDF, đợi xử lý xong rồi mở tab Antenna Type trong cửa sổ trích xuất. Cũng có thể chọn tài liệu trong Paper Library và nhấn Extract PDF.
3. Kết quả mẫu là Fractal Patch. Chọn dòng này, sau đó chọn một đoạn dẫn. Sierpinski xuất hiện ở trang 1, Vicsek ở trang 2 và H-Tree ở trang 3. Nhấp đúp đoạn dẫn hoặc chọn Open PDF page. Dòng chỉ có metadata sẽ không có số trang.
4. Quay lại tab trích xuất và chọn Export all… trước khi đóng. File antenna_type.json gồm tên PDF, SHA-256, family, status và candidates. Mỗi ứng viên có score, tags, evidence. File extraction.json cũng có trường recognition. Nội dung trích dẫn có thể chứa văn bản của tài liệu gốc.
5. Để lưu lựa chọn cá nhân, vào Paper Library → Edit / Notes → Antenna family. Khi nhập bài mới, thư viện chỉ gợi ý nhanh từ tiêu đề, từ khóa và trang đầu. Kết quả toàn văn có thể khác. UAD không tự sửa các nhãn đã lưu.

## Cách đọc kết quả

| Trạng thái | Ý nghĩa |
|---|---|
| Suggested | Có ứng viên nổi bật. Đối chiếu với mô tả và hình học trong bài. |
| Ambiguous | Hai điểm cao nhất chênh tối đa 2. Chọn thủ công sau khi xem từng đoạn dẫn. |
| Weak evidence | Điểm cao nhất dưới 4, chỉ có so sánh hoặc chỉ có metadata mà không có chữ trên trang. |
| No match | Có chữ nhưng không có cụm từ phù hợp. |
| No text | Không đọc được chữ và không có nhãn từ tiêu đề. Hãy dùng PDF đã OCR. |

Ngoài Suggested, family được để là Unclassified. Điểm không biểu diễn xác suất. Tiêu đề PDF có trọng số 10, đoạn đề xuất 8, tóm tắt hoặc từ khóa 6, phần mở đầu 5, chú thích 4, nội dung thường 2 và ví dụ so sánh 1. Giữ tối đa 8 đoạn khác nhau mỗi họ. Điểm bằng trọng số cao nhất cộng phần đóng góp còn lại tối đa 7. Số trang bắt đầu từ 1.

## Phạm vi

17 nhóm nhận dạng gồm Patch, Fractal Patch, Fractal, Dipole, Monopole, Yagi-Uda, LPDA, Vivaldi, Horn, Helical, Loop, PIFA, Slot, Bow-tie, Spiral, Reflector và Array. Ví dụ Rectangular patch array có thể hiện Patch kèm nhãn Rectangular và ứng viên phụ Array. Nhóm nhận dạng rộng hơn danh mục có thể dựng hình trong UAD. Patch parameters… chỉ tạo bản nháp Patch chữ nhật. Không dùng công cụ này để tái tạo trực tiếp patch fractal.

Bộ quy tắc ngoại tuyến xử lý văn bản tiếng Anh và một số thuật ngữ tiếng Việt. Không OCR, không phân tích ảnh, không gửi PDF ra ngoài và không gọi CST. Trích dẫn được bỏ qua từ tiêu đề tài liệu tham khảo nhận ra trên dòng riêng. Bố cục nhiều cột, từ bị ngắt dòng, metadata sai hay bài tổng quan có thể dẫn tới nhầm lẫn. Kiểm tra nguồn trước khi thiết kế.

## Kiểm tra bằng PowerShell

Chạy tại thư mục có main.py sau khi cài theo README.md. Thư mục kết quả phải chưa tồn tại.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_recognition -v
.\.venv\Scripts\python.exe -m research.extract assets/demo/demo_research.pdf exports/demo_064
Get-Content -Encoding UTF8 exports/demo_064/antenna_type.json
```
