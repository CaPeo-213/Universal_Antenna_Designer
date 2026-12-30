# UAD v0.6.0 • Research Dashboard & PDF Reader

## Cài đặt trên v0.5.2

Lưu công việc và đóng UAD. Sao lưu mã nguồn. Giải nén ZIP vào thư mục tạm. Gộp nội dung bên trong UAD_v0.6.0_Update vào thư mục chứa main.py và thay tệp trùng tên. Nếu đã tùy chỉnh config/app_config.yaml, giữ các tùy chỉnh và chỉ sửa version thành "0.6.0". Giữ .venv, config/cst_config.yaml và dữ liệu thiết kế.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -c "from PySide6.QtPdf import QPdfDocument, QPdfSearchModel, QPdfBookmarkModel"
.\.venv\Scripts\python.exe -m unittest tests.test_research -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

Lệnh kiểm tra import thành công sẽ không in gì. Nếu thiếu QtPdf, chạy lệnh sau với môi trường của dự án rồi kiểm tra lại. Không cần cài PyMuPDF.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tools.check_environment
```

## Thử nhanh với PDF mẫu

1. Chọn Nghiên cứu → Research Dashboard, sau đó chọn Sample paper. Không cần chạy CST. Tài liệu mẫu gồm ba trang minh họa hình học Sierpinski Carpet, Vicsek Plus và H-Tree. Đây là dữ liệu minh họa do UAD tạo.
2. Chọn Fit page để xem toàn trang. Nhấn Ctrl+F và gõ feed. Khi tìm xong có 6 kết quả. Nút Next hoặc phím F3 chuyển đến kết quả sau, Shift+F3 quay lại. Màu cam chỉ kết quả hiện tại, màu vàng chỉ các kết quả khác trên trang.
3. Chọn H-Tree trong Outline. Chọn Page text để đọc và sao chép văn bản. Contents ẩn hoặc hiện khung bên trái. Nhấn Ctrl+G, nhập 2 và Enter để tới trang 2.
4. Nhấn Ctrl+W để đóng tab. Nhấp đúp tài liệu trong Recent papers để trở lại trang 2. Có thể mở nhiều bài báo đồng thời. Mở lại cùng đường dẫn sẽ chuyển đến tab đã mở.

![Research Dashboard](Research_060.png)

![PDF Reader](Reader_060.png)

## Đọc tài liệu của bạn

Dùng Nghiên cứu → Open PDF, Ctrl+Shift+O, kéo một PDF vào Research Dashboard hoặc nhấp đúp tệp trong Project Tree. Home → Open data cũng nhận PDF. Tệp nằm nguyên tại vị trí cũ. Không gửi tài liệu lên mạng. Dùng PgUp và PgDown hoặc hai nút cạnh số trang để di chuyển. Fit width vừa chiều ngang. Có thể chọn 50–400%, giới hạn kích thước ảnh hiển thị để tránh dùng quá nhiều bộ nhớ với trang khổ lớn.

Properties hiển thị đường dẫn, số trang và các trường có sẵn trong metadata, không tự suy luận tác giả hay tiêu đề. Nếu tài liệu không có bookmark, tab Outline bị vô hiệu hóa. Văn bản nhiều cột có thể bị đảo thứ tự. Tài liệu scan vẫn xem được, phần tìm kiếm và Page text cần lớp chữ có sẵn. Chưa hỗ trợ OCR, PDF yêu cầu mật khẩu, AI phân tích hay tái dựng anten.

## Lịch sử và quyền riêng tư

Tối đa 20 mục gồm đường dẫn tuyệt đối, trang đang đọc và tổng số trang được lưu tại .uad/reading-history.json trong thư mục project mà ứng dụng đang sử dụng. Nếu dùng chung thư mục, người có quyền đọc thư mục cũng có thể đọc các đường dẫn. Clear history chỉ xóa danh sách và vị trí, không xóa tài liệu. Đổi trang sau đó sẽ ghi lại vị trí. Nếu tệp bị chuyển chỗ, dùng Open PDF để mở lại. Nếu thư mục không ghi được, vẫn đọc PDF và giữ lịch sử trong phiên làm việc.
