# UAD v0.6.1 • Paper Library & Database

## Cài đặt từ v0.6.0

Đóng UAD và sao lưu mã nguồn. Giải nén ZIP vào thư mục tạm. Gộp nội dung bên trong UAD_v0.6.1_Update vào thư mục chứa main.py. Thay các tệp trùng tên. Nếu đã tùy chỉnh config/app_config.yaml, giữ các tùy chỉnh và chỉ đổi version thành "0.6.1". Không thay .venv, projects, cấu hình CST hoặc dữ liệu vật liệu.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m unittest tests.test_paper_library -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Thử với tài liệu mẫu

1. Chọn Nghiên cứu → Sample paper và chuyển đến trang 2. Nhấn Add current PDF. UAD mở Paper Library. Đợi xuất hiện Added trong thanh trạng thái.
2. Nhấn Import PDFs và chọn lại assets/demo/demo_research.pdf. Thư viện báo Duplicate và chỉ giữ một mục.
3. Chọn Edit / Notes, nhập Collection là Fractal, đặt Tags là FR4, S11 và ghi chú “Điện môi cần kiểm tra”. Đánh dấu Favorite rồi Save. Gõ dien moi vào ô tìm kiếm để tìm ghi chú tiếng Việt không dấu.
4. Nhấp đúp để đọc tiếp trang 2. Khi mở lại ứng dụng, dùng Ctrl+Shift+L để kiểm tra ghi chú. Clear history trong Research Dashboard chỉ xóa lịch sử đọc, không xóa thư viện.

![Paper Library với dữ liệu minh họa](Paper_Library_061.png)

## Quản lý tài liệu nghiên cứu

- Nghiên cứu → Paper Library hoặc Ctrl+Shift+L mở một tab duy nhất. Open PDF chỉ mở để đọc. Add current PDF thêm tài liệu đang đọc vào thư viện.
- Import PDFs cho phép chọn nhiều tệp. Có thể kéo nhóm PDF vào Paper Library. Stop import dừng giữa các tệp. Các tệp đã nhập được giữ. Đóng tab sẽ dừng phần hàng đợi chưa xử lý. Tệp rất lớn hoặc ổ mạng chậm có thể làm giao diện tạm chờ trong lúc xử lý một tệp.
- Import log liệt kê đường dẫn và trạng thái của lần nhập gần nhất. PDF không đọc được, bị khóa hoặc không còn tồn tại sẽ báo lỗi riêng.
- Bản giống hệt về nội dung nhị phân được phát hiện qua SHA-256. PDF khác nội dung nhưng cùng DOI được giữ riêng và báo Added • same DOI. Với tài liệu đổi vị trí, chọn bản ghi cũ và dùng Relink PDF để chỉ đến bản giống hệt. Với bản đã chỉnh sửa, nhập dưới tên mới để giữ cả hai.
- Metadata lấy từ tiêu đề, tác giả trong PDF và tổng số trang. Nếu không có tiêu đề hữu dụng, dùng tên tệp. DOI gợi ý từ Subject, Keywords hoặc phần đầu trang đầu. Phân loại anten dựa trên từ khóa. Cả hai có thể sai, nhất là khi một bài có nhiều loại anten. Chưa sử dụng OCR, AI hoặc truy vấn DOI trực tuyến. Năm xuất bản để trống cho đến khi bạn điền.
- Edit / Notes cho phép sửa thông tin, đặt một Collection, nhiều Tags dạng văn bản, ghi chú và liên kết một project CST. Browse chỉ lưu đường dẫn .cst, không mở CST hoặc thay đổi mô hình. Nhấn Save để lưu. Properties hiển thị thông tin của mục đang chọn. Refresh đọc lại dữ liệu sau khi có thay đổi từ cửa sổ khác.
- Tìm kiếm trên tiêu đề, tác giả, năm, DOI, phân loại, bộ sưu tập, thẻ, ghi chú và đường dẫn. Kết hợp với bộ lọc nhóm anten, bộ sưu tập hoặc Favorites. Reset để hiện lại tất cả. Không lập chỉ mục toàn văn PDF.
- Giữ Ctrl hoặc Shift, chọn 2–4 mục và nhấn Compare để so sánh thông tin thư mục và ghi chú. Chưa trích xuất hoặc so sánh thông số RF như S11, gain.
- Remove có xác nhận và chỉ xóa bản ghi, ghi chú và liên kết trong SQLite. Không xóa file PDF hoặc CST. Lịch sử đọc vẫn tách biệt.

![Chỉnh sửa bản ghi](Paper_Editor_061.png)

## Lưu trữ, sao lưu và phục hồi

Cơ sở dữ liệu được tạo khi mở Paper Library lần đầu trong thư mục .uad của thư mục project hiện hành, mặc định là projects/.uad/papers.sqlite3. Tệp SQLite chứa đường dẫn tuyệt đối, metadata và ghi chú dưới dạng không mã hóa. Không có bản sao PDF hoặc CST trong đó. Nếu dùng chung thư mục, hãy kiểm tra quyền truy cập.

1. Nhấn Backup… và chọn một tên .sqlite3 mới. Chương trình từ chối ghi đè bản sao lưu đã tồn tại. Sao lưu riêng PDF, CST cùng thư mục kết quả và reading-history.json nếu cần.
2. Để khôi phục, đóng mọi cửa sổ UAD dùng chung cơ sở dữ liệu, giữ một bản sao thư mục .uad hiện tại, chuyển tệp papers.sqlite3 hiện tại và các tệp phụ cùng tên nếu có sang thư mục dự phòng. Sao chép bản backup vào .uad và đặt tên papers.sqlite3.
3. Mở lại Paper Library và kiểm tra các đường dẫn. Dùng Relink PDF hoặc Edit / Notes nếu đã di chuyển tài liệu hoặc project.
