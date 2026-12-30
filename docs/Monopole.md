# UAD v0.4.2 • Monopole Antenna

## Cài trên v0.4.1

Đóng UAD và sao lưu mã nguồn. Giải nén ZIP vào thư mục tạm. Sao chép nội dung bên trong UAD_v0.4.2_Update vào thư mục chứa main.py. Gộp thư mục và thay thế file cùng tên. Nếu đã tùy chỉnh config/app_config.yaml, chỉ cập nhật trường version thành "0.4.2". Giữ nguyên môi trường Python hiện có.

    Set-Location D:\Universal_Antenna_Designer
    .\.venv\Scripts\python.exe -m tools.list_antennas
    .\.venv\Scripts\python.exe -m unittest tests.test_monopole -v
    .\.venv\Scripts\python.exe -m unittest discover -s tests -v
    .\.venv\Scripts\python.exe main.py

Kỳ vọng 8 mẫu, 16 kiểm thử Monopole và 132 kiểm thử tổng cộng. Không gọi CST khi chạy các kiểm thử này.

## Thiết kế

Ctrl+L → Monopole → chọn mẫu → Open Designer. Đổi Template đặt lại các trường nhập. Lưu JSON trước khi đổi mẫu để giữ thay đổi. Các mẫu đều dùng thanh trụ đặc đứng theo +Z, tâm tại X = Y = 0. Quarter-Wave, Wire và Cylindrical có bán kính lần lượt 0,5 mm, 0,1 mm và 1 mm. Wire là trụ mảnh hữu hạn. Mô hình không bao gồm cáp, đầu nối hay đế điện môi.

- Automatic tính chiều dài phần kim loại L = k × 299,792458 / (4 × f_GHz) mm. Manual cho phép nhập Rod length trực tiếp. Chiều cao đỉnh tính từ mặt trên của ground là L + gap.
- Mặt đất nằm từ Z = −thickness đến Z = 0. Rectangular dùng Length X và Width Y, Circular dùng Radius. Các trường không áp dụng sẽ bị khóa. Mặt đất cần rộng hơn đường kính thanh. Ground giữ kích thước bạn nhập khi đổi tần số.
- Chọn PEC hoặc Copper cho cả hai phần. Copper dùng độ dẫn điện 5,8 × 10⁷ S/m. Kiểm tra vật liệu và độ mịn lưới trong CST thật.
- Tab 2D hiển thị mặt bằng, mặt cắt và chi tiết cổng phóng đại độc lập hai trục. Tab 3D giữ tỉ lệ trục. Tab VBA chỉ chứa lệnh hình học.
- Save Design JSON tạo file riêng trong projects/antenna_designs. Open Design JSON đọc lại mẫu. Hai file trong assets/demo là ví dụ hình học, không chứa kết quả solver.

## Thử nhanh

Mở assets/demo/demo_monopole_rectangular.json. Tại 2,45 GHz với k = 1, L = 30,591067 mm, gap = 1 mm, chiều cao đỉnh bằng 31,591067 mm. Mặt đất PEC 60 × 60 × 0,5 mm.

Mở assets/demo/demo_monopole_circular.json. Mẫu này dùng Copper và Manual, thanh dài 30 mm, bán kính 1 mm, khe 0,8 mm và đĩa bán kính 35 mm. Chiều cao đỉnh 30,8 mm.

## Kết nối CST Studio Suite 2024

- Chỉ vẽ hình học. Connect CST → New Project trống → Monopole Designer → Generate Geometry in CST. Kiểm tra UAD_Monopole gồm Monopole_Ground và Monopole_Rod. Lệnh này không thêm cổng. Lưu project trong CST.
- Mô phỏng. Lưu JSON hoặc dùng một mẫu trên. Connect CST → Thiết kế → Thiết lập mô phỏng → Open Design JSON. Kiểm tra dải quét, trở kháng và tần số monitor. Với mẫu chữ nhật, dải mặc định 1,96–2,94 GHz, cổng 50 Ω, ô monitor trống dùng 2,45 GHz. Lưu các dự án đang mở trước khi nhấn Create NEW CST project and apply setup. Chọn tên mới. Luồng này tự dựng cả hình học và cổng trong project mới.
- Kiểm tra History List và hai điểm Port 1 tại (0, 0, 0) và (0, 0, gap) mm. Xác nhận tiếp xúc, mesh quanh thanh và khe, biên và farfield monitor rồi mới chạy solver. Đối chiếu S11 và kiểm tra hội tụ. Chiều dài tự động chỉ là giá trị khởi tạo.
- Kết quả → Result Viewer để kiểm tra S11. Xuất FFS cùng lần chạy cho Gain & Efficiency và Radiation Pattern. Reports nhận JSON thiết kế hoặc .setup.json, S11 và FFS.

Gói đã được thử ngoại tuyến với PySide6 và đối tượng mô phỏng API. Cần xác minh lệnh VBA trên Windows và CST thật trước khi dùng kết quả.
