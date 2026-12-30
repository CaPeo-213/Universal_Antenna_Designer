# UAD v0.5.2 • Antenna Library & Generator Registry

[Cập nhật từ v0.5.1](Patch_GPU_052.md)

## Sử dụng

1. Chọn Thiết kế → Thư viện anten hoặc Ctrl+L. Nhấn lại để trở về tab đang mở.
2. Gõ rectangular, circular, chu nhat hoặc tron. Bộ lọc All families có sáu nhóm Patch, Dipole, Monopole, Yagi-Uda, Fractal và Fractal Patch.
3. Chọn mẫu, kiểm tra 2D Top / Section, 3D Model, Dimensions và VBA. Mẫu Patch tính ở 3,8 GHz với εr = 4,3 và đế dày 1,6 mm. Đây là hình học tính toán, chưa có kết quả solver.
4. Nhấp đúp hoặc nhấn Open Designer. Có thể đổi loại Patch trong cửa sổ thiết kế. Chọn lại vật liệu, tần số và thông số trước khi lưu JSON. Giá trị mặc định của Designer phụ thuộc vào thư viện vật liệu. Thư viện luôn hiển thị mẫu ban đầu.
5. Muốn tạo trong CST, kết nối và tạo project trống trước khi mở Designer. Kiểm tra hộp xác nhận. Simulation Setup và các Viewer giữ luồng thao tác cũ.

Đồng bộ thư viện theo [hướng dẫn](Environment_0421.md). Để khôi phục, dùng lại bản sao mã nguồn v0.5.0. Giữ các thiết kế và kết quả vừa tạo.

## Mở rộng thư viện

- antennas/registry.py định nghĩa AntennaSpec và GeneratorRegistry. Dùng ID chữ thường, chữ số và gạch dưới, bắt đầu bằng chữ. Mỗi ID và alias phải duy nhất sau chuẩn hóa.
- antennas/patch/provider.py là ví dụ đăng ký. Tạo provider cho họ mới, thêm vào PROVIDERS ở antennas/catalog.py rồi khởi động lại. Chỉ khai báo module tin cậy trong mã nguồn.
- factory nhận bản sao dict tham số và trả về đối tượng có generate() trả tuple (dict kích thước, str mã VBA). defaults() trả dict cho mẫu. Registry không gửi lệnh CST khi duyệt.
- preview(dimensions) tùy chọn trả hình học tương thích AntennaPreviewWidget. Hình học hiện hỗ trợ hộp và trụ kiểu patch. designer(window) tùy chọn mở trình thiết kế riêng. Không có callback này thì nút Open Designer bị khóa.
- VBAEngine.create_antenna dùng chung cho các generator. PatchRegistry.create và VBAEngine.create_patch giữ tương thích với bản cũ.
- Đăng ký một họ mới chỉ cung cấp khả năng liệt kê và sinh VBA. Cần triển khai thêm xử lý hình học đặc thù, thiết kế JSON, port, simulation và báo cáo tương ứng. Xem docs/Dipole.md cho ba mẫu Dipole và docs/Monopole.md cho ba mẫu Monopole.
