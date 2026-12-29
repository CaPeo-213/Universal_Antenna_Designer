# Universal Antenna Designer v1.5.0

[Automatic Parameter Sweep và RF Filter Designer • Hướng dẫn v1.5.0](docs/sweep150/README.md) · Design → RF Filters… hoặc Ctrl+L → Sweep…

[Matching Network Designer • Thư viện đồng bộ và hướng dẫn v1.4.0](docs/matching140/README.md) · Design → Matching Network…

[Array Antenna Designer Pro • 70 mẫu, 4 kiểu mảng và hướng dẫn kiểm thử](docs/array130/README.md) · Ctrl+L → Array Pro…

[Fractal Antenna Designer Pro • Hướng dẫn v1.2.0](docs/fractal120/README.md) · Ctrl+L → Fractal Pro…

[Antenna Library Pro • 61 mẫu và hướng dẫn mở thiết kế](docs/library110/README.md) · Ctrl+L

[UAD 0.9.0 • Xóa vật thể và tạo mặt trống](docs/CAD090.md)
[Professional CAD Workspace • Hướng dẫn và kiểm thử](docs/workspace089/README.md) · Overview → Open CAD demo → Chỉnh hình học…

[CAD Sketch, Boolean và tự gộp khi kéo](docs/sketch088/README.md) · Design → New CAD sketch… hoặc Research → Open reconstruction…

[Advanced CAD Editor • Bắt góc, vẽ khe và chỉnh nhóm đỉnh](docs/cad087/README.md) · Research → Open reconstruction… → Chỉnh hình học…

[Tham số hình học và zoom tại con trỏ](docs/param086/README.md) · Research → Open reconstruction… → Tham số hình học…

Bản sửa 0.8.5.1 sắp xếp vùng mới theo mặt và diện tích giảm dần, khe theo vị trí. Giữ nguyên thứ tự bản sửa edited_mm đã lưu. Kiểm thử bằng `python -m unittest tests.test_vector85 -v` (13 bài).

[Chỉnh hình học trực tiếp theo mm](docs/editor085/README.md) · Research → Open reconstruction… → Chỉnh hình học…

[So sánh dung sai vector và kiểm tra hai mặt](docs/vector084/README.md) · Research → Open reconstruction… → So sánh vector…

[Vector Geometry Reconstruction • Hướng dẫn và kết quả 7 PDF](docs/vector083/README.md)

[Batch PDF • Kết quả 7 tài liệu](docs/batch821/README.md) · Research → Batch PDF…

[OCR đa kiểu chữ và làm thẳng cạnh](docs/Precision_082.md) · Research → Extract PDF → Dimension Mapping

[Hai mặt anten, DGS và OCR tích hợp](docs/Paired_081.md) · Research → Extract PDF → Antenna Variants

[Antenna Variants • Tách các giai đoạn anten](docs/Variants_080.md) · Research → Extract PDF → Antenna Variants

[Auto Mapping • Bảng kích thước và liên kết hình học](docs/Mapping_079.md) · Research → Extract PDF → Auto Mapping

[Math OCR • Đọc công thức ảnh và số đo bản vẽ](docs/Math_OCR_078.md) · Research → Extract PDF → Math OCR

[Đọc công thức và suy luận kích thước](docs/Equations_077.md) · Research → Equation Analysis

[Đọc PDF nhiều hình và chọn vùng kim loại](docs/PDF_076.md) · Research → Geometry → Khoanh vùng PDF…

[Tối ưu từng chi tiết PDF](docs/Features_075.md) · Optimize in CST → Chi tiết PDF…

[Tối ưu toàn bộ Antenna Library và mô hình PDF](docs/Library_074.md) · Design → Antenna Library → Optimize in CST…

[Đồng bộ GPU, mesh và vật liệu](docs/Sync_073.md) · Simulation Setup và Optimize in CST

[Giới hạn mesh cells và thời gian tối ưu](docs/Mesh_072.md) · Design → Auto Design… → Optimize in CST…

[Tối ưu tự động với CST và chọn kim loại](docs/Optimization_071.md) · Design → Auto Design… → Optimize in CST…

[Tự động chọn và tính kích thước anten](docs/Automatic_070.md) · Design → Auto Design…

[Dựng trực tiếp trong CST 2024](docs/PDF_to_CST_069.md) · Research → Open reconstruction… → Generate in CST

[Dựng mô hình 2D/3D từ PDF](docs/Reconstruction_068.md) · Research → Extract PDF → Dimension Mapping → Reconstruct 2D / 3D…

[Ghép kích thước và hiệu chuẩn pixel/mm](docs/Dimension_Mapping_067.md) · Research → Extract PDF → Dimension Mapping

[Nhận dạng hình học anten](docs/Geometry_066.md) · Research → Extract PDF → Geometry

[Nhận dạng vật liệu và thông số điện môi](docs/Materials_065.md) · Research → Extract PDF → Materials

[Nhận dạng loại anten từ PDF](docs/Recognition_064.md) · Research → Extract PDF → Antenna Type

## Cài mới trên Windows x64

Bản đầy đủ đã tích hợp các cập nhật đến 0.8.3. Giải nén vào thư mục riêng. Mở PowerShell tại thư mục chứa main.py, dùng Python 3.9 x64.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tools.check_environment
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

Kiểm tra đường dẫn cài đặt trong config/cst_config.yaml trước khi kết nối CST. Giữ bản cũ để sử dụng các dự án và cơ sở dữ liệu cá nhân. Hướng dẫn cập nhật trong docs dành cho từng phiên bản cũ, có thể bỏ qua các bước chép đè khi cài mới.

[Cài đặt và thử Patch parameters](docs/Patch_063.md)

[Cập nhật từ v0.6.1 và trích xuất PDF](docs/Extraction_062.md)

[Cập nhật từ v0.6.0 và sử dụng Paper Library](docs/Paper_Library_061.md)

[Cập nhật từ v0.5.2 và sử dụng Research Dashboard](docs/Research_060.md)

[Hướng dẫn cập nhật từ v0.5.1 và chạy GPU](docs/Patch_GPU_052.md)

[Cập nhật và mở Fractal Patch](docs/Fractal_Patch.md). Ctrl+L → Fractal Patch → Cross-Slot Patch I hoặc II → Open Designer.

[Thiết kế lưỡng cực fractal](docs/Fractal.md)

[Thiết kế Yagi-Uda](docs/Yagi.md)

## Sử dụng

- Home → Demo mở 4 tab. Trong tab Automatic Report chọn Generate Report để kiểm tra Word, PDF, Excel.
- Ctrl+L → chọn mẫu Patch → Open Designer → Open Design JSON mở các thiết kế trong projects/antenna_designs. Design → Simulation Setup cho phép xem trước. Kiểm tra nền, port và monitor trước khi chạy solver.
- Results → Radiation Pattern → Open FFS và chọn assets/demo/demo_pattern.ffs. 
- CST → Detect API → Connect CST. Dùng CST → Open Project để mở dự án trong CST. Nhấp đúp .cst trong cây chỉ đọc S11. Các lệnh VBA chỉ mở khi đã kết nối và có dự án.
- Chẩn đoán API riêng bằng .\.venv\Scripts\python.exe -m tools.check_cst. Lệnh này khởi tạo CST thật. Bộ unittest chạy ngoại tuyến.
- config/cst_config.yaml giữ đường dẫn CST bạn cung cấp. default_project_dir mặc định là projects tính từ thư mục chứa main.py. Có thể dùng đường dẫn tuyệt đối. Các đường dẫn lịch sử nằm trong JSON và dữ liệu CST cũ được giữ nguyên.

## Sơ đồ mã nguồn

| Thư mục | Trách nhiệm |
|---|---|
| core, config | Đường dẫn, cấu hình, phiên bản, nhật ký và vật liệu |
| gui | Dashboard, Ribbon, xử lý nút CST, hộp thoại thiết kế và vật liệu |
| antennas/patch, preview | Tính kích thước, tạo VBA, hình học xem trước |
| designs, materials | Đọc ghi thiết kế và quản lý vật liệu |
| cst_engine | Kết nối CST, quản lý dự án và thực thi VBA |
| simulation | Thiết lập mô phỏng, kiểm tra và chạy solver |
| results, farfield, radiation | S11, VSWR, Gain, hiệu suất, giản đồ 2D/3D |
| reports | Mã xuất DOCX, PDF, XLSX |
| assets/demo, assets/templates | Dữ liệu thử và mẫu Excel nội bộ |
| tests, tools | Kiểm thử tự động và chẩn đoán CST |
| projects, exports, logs | Thư mục trống dành cho dữ liệu mới |

Các thư mục uad034 đến uad039 và các launcher main_v... không còn cần thiết trong bản này. Không chép chúng vào thư mục mới. Dữ liệu mẫu của chương trình nằm trong assets, không sửa nhầm mẫu Excel thành báo cáo. File đầu ra mặc định trong projects/reports.

Gói này không kèm dự án CST hay nhật ký cá nhân.

## Antenna Library

Mở Design → Antenna Library hoặc Ctrl+L. Xem [hướng dẫn thư viện](docs/Antenna_Library.md).

## Dipole Designer

Chọn Ctrl+L → Dipole. Xem [hướng dẫn v0.4.1](docs/Dipole.md). Có thể mở trực tiếp assets/demo/demo_dipole.json trong Dipole Designer hoặc Simulation Setup.

## Monopole Designer

Chọn Ctrl+L → Monopole. Xem [hướng dẫn v0.4.2](docs/Monopole.md). Hai mẫu JSON ở assets/demo/demo_monopole_rectangular.json và assets/demo/demo_monopole_circular.json.
