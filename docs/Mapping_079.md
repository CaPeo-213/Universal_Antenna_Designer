# UAD 0.7.9 • Automatic Dimension Mapping

Giải nén sang thư mục mới. Giữ lại thiết kế và thư viện cũ. Có thể dùng lại môi trường Python 3.9 x64 của 0.7.8. Nếu cài mới, chạy trong thư mục chứa main.py bằng PowerShell.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_auto_mapping -v
.\.venv\Scripts\python.exe main.py
```

Bảng có văn bản đọc được trực tiếp bằng PyMuPDF. Để xử lý số trên ảnh và bảng ảnh hai cột, cài Tesseract kèm eng theo [Math OCR](Math_OCR_078.md). Không cần mở CST để đọc PDF.

## Thử với dữ liệu mẫu

1. Chọn **Nghiên cứu → Extract PDF** và mở lại PDF cần đọc. Thử trước với **assets/demo/demo_mapping_079.pdf**.
2. Vào **Auto Mapping → Bảng kích thước**. Mẫu có Wsub 60 mm, Lsub 40 mm và Wf 3,2 mm. Bảng dọc, hàng ký hiệu trên hàng giá trị và các cặp ký hiệu cạnh giá trị đều được hỗ trợ. Ưu tiên ô PDF có đơn vị. Một ô có thể chưa ghép nếu chưa phân tách được chi tiết.
3. Trong **Liên kết hình học**, chọn một dòng. Vạch hồng biểu thị khoảng đo trên hình đã phân đoạn. Mẫu ghép hai trục đế và cho xấp xỉ 12,5 px/mm. Chọn **Xem trang PDF** để kiểm tra chú thích. Số hình ở đây là thứ tự ảnh được tách trong trang.
4. **Sửa ô OCR** cho phép nhập lại dạng Ws = 24 mm khi nhận nhầm ký hiệu hoặc dấu thập phân. OCR* chỉ ô đã sửa. Chứng cứ gốc vẫn được giữ. Nếu thiếu đơn vị, chỉ bổ sung khi có căn cứ cho cả bảng hoặc hình. Đơn vị đã in sẵn được giữ nguyên. Trường hợp suy luận mm dựa trên ít nhất hai giá trị khớp ở hai trục được đánh dấu trong mô tả.
5. Xác minh từng liên kết trước khi chuyển tới **Dimension Mapping**. Nút chuyển chỉ điền mm cho kích thước toàn chi tiết. Với một đoạn con, dùng đoạn đánh dấu để đối chiếu, không áp chiều dài đó cho cả patch. Có thể hiệu chuẩn thủ công. Các thay đổi ở Auto Mapping dùng cho ánh xạ và xuất dữ liệu, không tự sửa công thức hay chạy CST.
6. **Export all…** lưu dimension_tables.csv, automatic_mapping.csv và dimensions.json cùng các tệp trích xuất. Cột table_id liên kết tới id trong bảng kích thước. Dữ liệu pixel dùng hệ tọa độ ảnh phân đoạn. Với X, segment gồm x đầu, y và x cuối. Với Y, segment gồm y đầu, x và y cuối.

## Cách đánh giá

Ưu tiên số từ bảng khi có cả bảng và số trên hình cho cùng chi tiết và trục. Hai số trong bảng xung đột sẽ không làm mốc tự động. Khi chưa có tỷ lệ, chỉ hiệu chuẩn từ nhóm mốc đủ nhất quán trên cả hai trục, giữ nguyên hiệu chuẩn thủ công. “Khớp” chỉ thể hiện nhất quán tỷ lệ. “Lệch tỷ lệ”, “Khác bảng” hoặc “Kiểm tra vị trí” cần xem bản gốc. Không tự suy đoán W1, W2 là các khe tương ứng. Với SlotW1, SlotL2 thứ tự khe chỉ là gợi ý.

Giới hạn gồm đường đo xiên, hình phối cảnh, bảng ảnh nhiều cột, ô gộp, chú thích quá nhỏ và hình nhiều lớp. Việc nối bảng với hình khác trang dựa trên chú thích, tỷ lệ khung đế hoặc chi tiết duy nhất ở trang liền kề. Cần kiểm tra lại khi có nhiều biến thể anten. Không phải mọi bài báo đều có bảng kích thước hình học.
