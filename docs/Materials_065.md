# UAD 0.6.5 • Nhận dạng vật liệu từ bài báo

## Thử với PDF có sẵn

1. Mở Nghiên cứu → Open PDF → assets/demo/demo_materials.pdf.
2. Chọn Extract PDF, chờ xử lý xong rồi mở tab Materials. Có thể dùng Extract PDF cho tài liệu đã chọn trong Paper Library.
3. Chọn từng hàng để xem ngữ cảnh, số trang và vị trí trong bảng. Nhấp đúp hàng hoặc nhấn Open PDF page để mở bản gốc.
4. Chọn Rogers RO4350B → Use in rectangular Patch… Kiểm tra εr, tan δ và độ dày. Nhấp đúp hai dòng Frequency và Copper thickness để điền 3,8 GHz và 0,035 mm. Có thể sửa tay. Chọn Preview and save draft… và đặt tên JSON mới.
5. Nhấn Ctrl+L → Rectangular Patch → Open Designer → Open Design JSON để kiểm tra bản nháp. Tên vật liệu và thông số lưu trong JSON. Nếu giá trị khác thư viện, trình thiết kế dùng chế độ tùy chỉnh. Kiểm tra lại trước khi kết nối CST.

| Vật liệu mẫu | εr | tan δ | h (mm) |
|---|---:|---:|---:|
| FR4 | 4,3 | 0,02 | 1,6 |
| Rogers RO4350B | 3,48 | 0,0037 | 0,762 |
| Rogers RT/duroid 5880 | 2,2 | 0,0009 | 0,508 |

Đây là dữ liệu minh họa để thử phần mềm. Cần đối chiếu đúng mã vật liệu, tần số và phương pháp đo trước khi dùng số liệu thực tế.

## Cách đọc kết quả

| Trạng thái | Xử lý |
|---|---|
| Complete | Có một vật liệu và đủ ba thông số trên cùng bản ghi. Kiểm tra bản gốc trước khi dùng. |
| Partial | Thiếu ít nhất một thông số. UAD không điền từ thư viện. |
| Conflicting values | Một thông số có nhiều giá trị trong cùng bản ghi. Ô đó để trống khi chuyển sang Patch. |
| Multiple materials | Đoạn chứa nhiều vật liệu. Không chuyển tự động. |
| Unassigned | Có thông số nhưng không xác định được vật liệu. Không chuyển tự động. |

UAD giữ các hàng độc lập. Các hàng khác nhau của cùng vật liệu có thể ứng với tần số hoặc lớp khác nhau. Không ghép tự động giữa các hàng. Nút chuyển chỉ bật khi chọn được một vật liệu và ít nhất một giá trị phù hợp với Patch. Kiểm tra tần số và chiều dày đồng riêng, vì các ứng viên này được tìm trên toàn bài.

Bộ quy tắc đọc văn bản tiếng Anh và một số thuật ngữ tiếng Việt. Nhận dạng FR4, một số dòng Rogers, Taconic, PTFE, polyimide và alumina. Tên hãng đơn lẻ chưa xác định được mã cụ thể. Đọc εr/Dk, tan δ/Df và chiều dày nền. Df dạng phần trăm được chia cho 100. Độ dày có đơn vị mm, µm, um, mil, mils hoặc cm được chuyển về mm. UAD không phân tích ảnh, không chạy OCR và không tự suy ra thông số theo tần số. Bảng gộp ô, công thức phức tạp hoặc PDF nhiều cột có thể dẫn đến bỏ sót hay ghép nhầm. Không tự sửa thư viện vật liệu hoặc chạy CST.

## Lưu và kiểm thử

Nhấn Export all… trước khi đóng tab để lưu materials.json và extraction.json. Tệp materials.json xuất ra chứa bằng chứng trích xuất và SHA-256 của tài liệu. Giữ riêng tệp này với config/materials.json của UAD. Có thể kiểm tra từ PowerShell tại thư mục chứa main.py sau khi cài đặt theo README.md. Thư mục kết quả phải chưa tồn tại.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_dielectrics -v
.\.venv\Scripts\python.exe -m research.extract assets/demo/demo_materials.pdf exports/demo_065
Get-Content -Encoding UTF8 exports/demo_065/materials.json
```
