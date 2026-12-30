# UAD v1.1.0 · Antenna Library Pro

Bản này tiếp tục từ v0.9.0. Giữ 19 mẫu cũ và bổ sung 42 cấu trúc phẳng. Không yêu cầu cài các phiên bản trung gian. Không cần kết nối CST để chọn mẫu, dựng hình và xuất dữ liệu.

## Chạy trên Windows

Giải nén vào thư mục riêng. Mở PowerShell tại thư mục chứa main.py. Có thể dùng môi trường của v0.9.0 hoặc tạo mới với Python 3.9 x64.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Chọn và chỉnh mẫu

1. Nhấn Ctrl+L hoặc **Thiết kế → Thư viện anten**. Tìm theo tên, mã hoặc chọn nhóm. Gõ **pro_** để chỉ xem 42 mẫu mới.
2. Chọn **Slot Patch → U**. Đặt 3,8 GHz, FR4, h = 1,6 mm và tỷ lệ 1. Nhấn **Tính lại** sau mỗi lần đổi đầu vào. Giá trị vật liệu lấy từ Material Manager. Tỷ lệ 0,5 đến 2 điều chỉnh kích thước phần bức xạ, giữ nguyên độ dày nền và đồng.
3. Kiểm tra TOP, 3D Model, BOTTOM nếu có mặt sau, Dimensions và VBA. DGS xuất hiện ở BOTTOM. Khi chọn mẫu mới, kiểm tra lại tần số và vật liệu vì chương trình giữ lựa chọn gần nhất trong tab.
4. Nhấn **Open Designer… → Chỉnh hình học…**. Kích thước chuyển sang CAD là ảnh chụp hình học tại thời điểm mở. Nếu muốn tính lại từ tần số, quay về thư viện. Ở CAD, bạn có thể sửa biên dạng, gán ràng buộc và xóa vùng như v0.9.0.
5. Nhấn **Áp dụng → Export model…** và chọn nơi xuất mới. Muốn mở lại, chọn **Nghiên cứu → Mở mô hình dựng lại…** và tìm design.json. Dữ liệu dùng định dạng pdf_planar của UAD cho phép lưu đường bao theo mm. Không cần có tệp PDF.
6. Khi dùng **Optimize in CST…**, xác nhận cổng trước. Với patch và monopole, chọn giữa đường cấp gần mép dưới ở nơi có đồng phía sau. Với dipole, nhấp hai nhánh sát khe giữa theo trục X. Kiểm tra hai đầu cổng. Tối ưu Pro hỗ trợ co giãn toàn hình theo X/Y trước khi gán ràng buộc. Chỉnh kích thước từng khe bằng CAD.

![Thư viện Pro](library.png)

## Danh mục 42 mẫu mới

![Hình học từng mẫu](index.png)

| Nhóm | Số mẫu | Đặc điểm |
|---|---:|---|
| Slot Patch | 12 | Xẻ khe trên mặt bức xạ |
| Contour Patch | 8 | Thay đổi đường bao ngoài |
| Printed Monopole | 10 | Ground ngắn và đường cấp in |
| Printed Dipole | 6 | Hai nhánh đối xứng, khe ở giữa |
| DGS Patch | 6 | Xẻ khe trên ground |

## Ví dụ

Ba thư mục trong assets/demo/library110 đều có design.json, ảnh, mã VBA, OBJ, DXF và dữ liệu đường bao.

- pro_printed_dipole_bowtie dùng 0,9205 GHz.
- pro_dgs_patch_dumbbell dùng 2,45 GHz.
- pro_slot_patch_u dùng 3,8 GHz.

## Phạm vi kỹ thuật

Kích thước ban đầu của patch và bề rộng microstrip lấy từ bộ tính patch chữ nhật sẵn có. Khe và biên dạng dùng tỷ lệ hình học. Dipole và monopole dùng bước sóng ước lượng với điện môi hiệu dụng (εr + 1)/2. Các đường tròn mới được xấp xỉ bằng đoạn thẳng. Dữ liệu mm là nguồn hình học khi xuất. Lưới 240 × 240 dùng cho chọn cổng và đối chiếu. Khi thay đổi mạnh hình học, kiểm tra vị trí cổng trên cả hai mặt.

Tần số nhập là mục tiêu khởi tạo. Các ví dụ chưa đo hoặc chạy solver để xác nhận cộng hưởng, S11, gain, phân cực hay phối hợp trở kháng. File geometry.bas chỉ tạo hình học trong project mới. Kiểm tra vật liệu, port, mesh, boundary và dải quét trước khi mô phỏng CST.

## Kiểm thử

```powershell
python -m unittest tests.test_library110 -v
python -m unittest discover -s tests
```

Module antennas/pro.py sinh mẫu. Các mẫu cũ giữ registry riêng. GUI ghép hai danh mục khi duyệt để giữ nguyên đường gọi của các bộ tính cũ.
