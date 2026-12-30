# UAD 0.6.9 • PDF to CST

**Generate in CST** chuyển mô hình đã duyệt tới dự án MWS mới bằng CST Python API. Có thể mở một thiết kế đã lưu hoặc dùng kết quả vừa tái dựng. Không cần nhập macro bằng tay. Nút Export model… vẫn xuất OBJ, ảnh, JSON và macro độc lập như bản 0.6.8.

![Vị trí nút Generate in CST ở góc dưới bên phải](PDF_to_CST_069.png)

## Thử lần đầu trên Windows

1. Giải nén vào thư mục mới. Làm theo README.md để cài môi trường Python 3.9 x64. Kiểm tra cst_install_dir và python_api_paths trong config/cst_config.yaml với vị trí cài CST Studio Suite 2024 trên máy.
2. Chạy main.py. Nếu muốn chẩn đoán trước, chọn CST → Detect API rồi Connect CST. Nút Generate in CST cũng tự kết nối khi chưa có kết nối.
3. Chọn **Nghiên cứu → Mở mô hình dựng lại…** và mở **assets/demo/reconstructed_068/design.json**. Đây là mẫu lưu từ phiên bản trước. Mẫu có 9 vùng khoét và bật lớp ground mặt sau.
4. Kiểm tra vật liệu, εr, tan δ, độ dày nền, PEC, lề nền và mặt kim loại. Sau khi sửa thông số, nhấn **Update preview** để mở khóa nút gửi.
5. Giữ tùy chọn **Merge edge-connected PEC in CST** nếu muốn hợp nhất các khối liền nhau. Mở 3D stack rồi nhấn **Generate in CST** ở góc dưới bên phải.
6. Chọn tên dự án mới, ví dụ D:\Universal_Antenna_Designer\projects\Sierpinski_069.cst. Kiểm tra bảng tóm tắt và nhấn Yes. CST có thể mất thời gian khởi động hoặc xử lý phép hợp khối. Đợi thông báo hoàn tất.
7. Kiểm tra mô hình trong CST. Dự kiến với mẫu này, UAD gửi 3 mục History, gồm vật liệu và các lớp, sau đó hai nhóm lệnh cho 58 khối PEC. Chế độ gộp tạo 57 lệnh Solid.Add. Kiểm tra một vùng dẫn chính, 9 vùng khoét, nền khoảng 125,296 × 99,955 mm và lớp ground riêng trước khi mô phỏng.

## Dựng từ bài báo của bạn

Mở Nghiên cứu → Open PDF… → Extract PDF → Geometry. Kiểm tra Region mask, sau đó vào Dimension Mapping. Chọn đúng hình, xác nhận tỷ lệ hoặc nhập mốc chuẩn nếu cần. Bấm Reconstruct 2D / 3D… → Update preview → Generate in CST. Dùng assets/demo/demo_dimensions.pdf trang 1 để thử quy trình này. Tỷ lệ chưa xác định hoặc đang mâu thuẫn sẽ khóa bước dựng hình. Không dùng hình không đúng tỷ lệ để suy ra kích thước chế tạo.

## UAD gửi và lưu gì?

- Tạo một MWS mới bằng new_mws. UAD không ghi hình lên dự án đang mở. Tên .cst và thư mục dữ liệu cùng tên phải chưa tồn tại.
- Gửi từng nhóm lệnh vào model3d.add_to_history. Tạo vật liệu UAD_PDF_Dielectric theo εr, tan δ và tần số tham chiếu. Dùng PEC cho các khối dẫn. Tên nền trong PDF là nhãn tham khảo.
- Chỉ hợp nhất các khối trong cùng lớp mẫu có chung đoạn cạnh với chiều dài dương. Các khối chạm góc, hai nhánh tách rời, nền và ground bổ sung được giữ riêng. Các khe vẫn phụ thuộc mặt nạ từ hình PDF.
- Sau khi gửi xong, lưu dự án với allow_overwrite=False, kiểm tra tệp có dữ liệu rồi cập nhật dự án đang chọn của UAD. Lưu bản JSON riêng trong antenna_designs thuộc thư mục dự án cấu hình của UAD. Trạng thái vba_submitted cho biết lệnh đã được gửi. Không có bước đọc ngược kiểm chứng hình học điện từ.
- Hình học được dựng bằng các hộp PEC liền nhau. Đường cong vẫn phụ thuộc độ phân giải ảnh. UAD không tự thêm port, biên, monitor, mesh hay chạy solver cho mô hình PDF. Không bật ground kín nếu bài báo dùng ground có khe hoặc ground một phần.

## Xử lý sự cố

| Hiện tượng | Cách kiểm tra |
|---|---|
| Generate in CST bị mờ | Sửa ô nhập sai và nhấn Update preview. |
| Không tìm thấy CST API | Kiểm tra config/cst_config.yaml và phiên bản Python. Lệnh python -m tools.check_cst sẽ mở kết nối CST thật. |
| Trùng đường dẫn | Chọn tên mới cho cả tệp và thư mục dữ liệu đi kèm. |
| Thất bại khi gửi History | Xem tên bước và số mục đã nhận trong nhật ký. Có thể có cửa sổ CST chứa mô hình dở dang. Kiểm tra trước khi đóng. UAD vẫn giữ tham chiếu dự án trước đó. |
| Lỗi Solid.Add | Kiểm tra các cạnh nhỏ, thử lại bằng tên mới và bỏ chọn Merge edge-connected PEC in CST. Kiểm tra tiếp xúc trong CST. |
| Đã lưu CST nhưng lỗi JSON | Giữ dự án .cst. Kiểm tra quyền ghi thư mục antenna_designs và dùng Export model… để lưu bản nháp nếu cần. |

Các kiểm thử tự động dùng API mô phỏng và không tạo tệp mô phỏng CST thật. Cần xác nhận chạy trực tiếp trên Windows với CST 2024.
