# Universal Antenna Designer v1.2.0 · Fractal Antenna Designer Pro

## Khởi động

Giải nén vào thư mục riêng để giữ cấu hình và dự án cũ. Mở PowerShell tại thư mục chứa main.py. Có thể dùng môi trường v1.1.0 hoặc tạo mới bằng Python 3.9 x64.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Chọn **Thiết kế → Thư viện anten** hoặc **Ctrl+L**, rồi nhấn **Fractal Pro…** ở bên phải bộ lọc nhóm. 61 mẫu của thư viện cũ vẫn nằm trong danh sách. Công cụ mới có bộ tham số riêng.

![Cửa sổ thiết kế](designer.png)

## Thử nhanh

1. Chọn Sierpinski cấp 3, hệ số 1, kích thước 30 mm, lề 4 mm. Chọn FR4, h = 1,6 mm, đồng 0,035 mm, f₀ = 3,8 GHz và 50 Ω.
2. Nhấn **Dựng lại**. Hình có 13 khe tam giác. Kiểm tra chấm đỏ P1, xoay ở tab 3D và kiểm tra mã trong VBA.
3. Nhấp một điểm trên đồng ở tab 2D để đổi cổng. Hoặc bỏ chọn **Tự chọn điểm trên đồng**, nhập X/Y tính từ tâm bo, rồi nhấn **Dựng lại**. Thử nhấp vào khe. Phần mềm chặn xuất cho tới khi dựng lại hợp lệ. Chọn lại tự động nếu cần.
4. Chọn **Custom** rồi đánh dấu từ 1 đến 8 ô trong lưới 3 × 3. Ô xanh tạo khe, ô màu đồng tiếp tục quy tắc ở cấp sau. Để thử dạng thảm, chỉ chọn ô giữa và đặt cấp 3. Kết quả có 73 khe.
5. Nhấn **Export model…** rồi chọn thư mục cha. Ứng dụng tạo thư mục mới. Dùng **Mở cấu hình…** để đọc lại fractal.json hoặc công thức gốc trong design.json.

![Tám mẫu](gallery.png)

## Các tham số hình học

| Họ | Cấp | Hệ số từ 0,70 đến 1,00 |
|---|---|---|
| Sierpinski | 1–5 | Cạnh tam giác con bằng hệ số nhân 1/2. Khe nhỏ hơn tam giác giữa để giữ cầu đồng. |
| Koch | 1–4 | Điều chỉnh chiều cao đỉnh trên đoạn giữa. Hệ số 1 tạo biên Koch chuẩn. |
| Minkowski | 1–3 | Điều chỉnh độ sâu nếp gấp theo đoạn cha. |
| Hilbert | 1–5 | Bước lưới con bằng hệ số nhân 1/2. |
| Peano | 1–3 | Bước lưới con bằng hệ số nhân 1/3. |
| Cantor | 1–5 | Khoét dải giữa và lặp trên hai dải bên với chiều rộng con bằng hệ số nhân 1/3. |
| Vicsek | 1–3 | Khoét bốn góc và lặp trên năm ô chữ thập. |
| Custom | 1–3 | Bước ô con bằng hệ số nhân 1/3. |

Với các họ thay đổi kích thước ô con, chọn từ cấp 2 để thấy tác dụng. Kích thước là chiều lớn nhất của biên patch hoặc đường tâm trước khi tạo bề rộng. Minkowski, Hilbert và Peano dùng nét đồng hữu hạn. Nếu các nhánh quá sát, giảm rộng nét hoặc cấp lặp. Kiểm tra khe hở và khả năng chế tạo trước khi đặt PCB.

## Cổng và CST Studio Suite 2024

Các mẫu dùng đồng TOP, một lớp điện môi và ground đặc. P1 là cổng rời theo Z từ ground tới TOP. P1 bám tâm ô trên lưới chọn 600 × 600. Thanh trạng thái hiển thị tọa độ thực. Biên dạng kim loại được lưu bằng tọa độ mm. Chọn tự động chỉ tìm điểm nằm trên đồng. Cần tối ưu vị trí, phối hợp trở kháng và kiểm tra phân bố dòng bằng mô phỏng.

- **Generate in CST…** sử dụng kết nối CST có sẵn của UAD. Chọn đường dẫn project .cst mới và xác nhận. UAD gửi vật liệu, hình học, cổng, cấu hình Time Domain, dải 0,8 f₀ đến 1,2 f₀ và biên mở. Không tự chạy solver.
- **geometry.bas** chỉ dựng hình. **fractal_setup.bas** đã bao gồm hình học và phần thiết lập CST. Chọn một macro cho mỗi project 3D trống để tránh tạo trùng.
- **design.json** lưu hình học UAD. Mở trong Nghiên cứu → Mở mô hình dựng lại… nếu cần chỉnh trực tiếp. Khi chỉnh, giữ điểm cấp trên đồng. Nếu đã sửa đường bao thủ công, mở lại bằng Open reconstruction… để giữ các thay đổi. Mở cấu hình trong Fractal Pro sẽ dựng lại từ quy tắc gốc.
- **fractal.json** lưu cấu hình sinh hình. OBJ, DXF và PNG dùng để đối chiếu mô hình.
- Các ví dụ ở assets/demo/fractal120. Sierpinski, Custom và Peano có đầy đủ gói xuất. Năm thư mục còn lại có cấu hình để dựng lại.

Tần số đặt dải mô phỏng và tham chiếu tổn hao. Người dùng đặt kích thước riêng. Ví dụ chưa xác nhận cộng hưởng, S11, gain, hiệu suất hay độ chính xác macro trên CST thật.

## Kiểm thử

```powershell
python -m unittest tests.test_fractal120 -v
python -m unittest discover -s tests
```

Kiểm thử CST dùng đối tượng mô phỏng API để kiểm tra chuỗi lệnh. Trên Windows cần kiểm tra trực tiếp mô hình, đơn vị, vị trí P1, vật liệu và lưới trước khi chạy solver.
