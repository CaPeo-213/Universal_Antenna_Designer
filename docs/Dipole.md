# UAD v0.4.1 • Dipole Antenna

## Cập nhật từ v0.4.0

Đóng UAD, lưu công việc và sao lưu mã nguồn. Giải nén vào thư mục tạm. Sao chép nội dung bên trong UAD_v0.4.1_Update vào thư mục có main.py. Gộp các thư mục và thay tệp cùng tên. Nếu đã tùy biến config/app_config.yaml, chỉ đổi version thành "0.4.1". Gói này dùng lại môi trường Python của v0.4.0.

    Set-Location D:\Universal_Antenna_Designer
    .\.venv\Scripts\python.exe -m tools.list_antennas
    .\.venv\Scripts\python.exe -m unittest tests.test_dipole -v
    .\.venv\Scripts\python.exe -m unittest discover -s tests -v
    .\.venv\Scripts\python.exe main.py

## Mô hình

Dùng Ctrl+L → Dipole → Open Designer. Chọn mẫu mới sẽ đặt lại các ô nhập. Ba mẫu dùng chung hai trụ dẫn điện đặc, đồng trục, đối xứng qua gốc tọa độ. Bán kính mặc định của Half-Wave, Wire và Cylindrical lần lượt là 0,5 mm, 0,1 mm và 1 mm. Wire dùng hình học trụ mảnh hữu hạn. Không có balun, cáp đồng trục, vỏ cách điện hay mặt đất. PEC là dẫn điện lý tưởng. Copper dùng độ dẫn điện 5,8 × 10⁷ S/m với mô hình vật liệu Normal.

- Automatic tính chiều dài từ đầu ngoài đến đầu ngoài L = k × 299,792458 / (2 × f_GHz) mm. Mỗi nhánh dài (L − gap) / 2. Đặt k = 1 để lấy nửa bước sóng tự do. Giá trị khởi tạo 0,95 dùng để thử, cần xác nhận cộng hưởng qua S11.
- Manual cho phép nhập chiều dài một nhánh. L = 2 × arm + gap. Tần số lúc này là tần số thiết kế dùng cho mô phỏng.
- Mỗi nhánh phải dài hơn bán kính. Dữ liệu hình học dùng mm. Hình 2D phóng riêng trục dọc và ngang để thấy khe hẹp. 3D giữ tỉ lệ trục. Vạch màu xanh biểu diễn vị trí cổng dự kiến.
- Save Design JSON ghi tệp mới trong projects/antenna_designs. Open Design JSON đọc thiết kế Dipole. Dùng Patch Designer để sửa JSON của Patch.

## Kiểm tra mẫu

Dùng Open Design JSON để mở assets/demo/demo_dipole.json. Mẫu 2,45 GHz trục Z, PEC, gap 1 mm, k = 0,95 cho mỗi nhánh dài 28,561514 mm và toàn bộ dài 58,123028 mm. Đây là kích thước tính toán, chưa có dữ liệu solver. Chọn Manual, thay chiều dài nhánh rồi lưu tệp mới và mở lại.

## Hai cách đưa vào CST 2024

1. Chỉ tạo hình học. Connect CST → New Project trống → Dipole Designer → Generate Geometry in CST. Kiểm tra hai nhánh và lưu project. Chức năng này không thêm port hoặc chạy solver.
2. Mô phỏng. Lưu thiết kế JSON trước. Connect CST → Thiết kế → Thiết lập mô phỏng → Open Design JSON. Chọn JSON vừa lưu hoặc mẫu. Với thiết kế mặc định kiểm tra Fmin 1,96 GHz, Fmax 2,94 GHz và trở kháng 50 Ω. Bỏ trống monitor để lấy 2,45 GHz. Lưu mọi công việc đang mở, chọn Create NEW CST project and apply setup rồi đặt tên mới. Luồng này tự tạo lại cả hai nhánh trong dự án mới, không cần chạy bước 1.

Kiểm tra Port 1 từ −gap/2 đến +gap/2 trên trục đã chọn. Với mẫu Z, hai điểm là (0,0,−0,5) và (0,0,+0,5) mm. Hai tọa độ còn lại bằng 0. Xem History List, kiểm tra tiếp xúc, vật liệu, biên và mesh tại dây và khe. Chỉ đánh dấu xác nhận và chọn Run Solver sau khi kiểm tra xong. So sánh thêm kết quả khi làm mịn lưới. Mở Result Viewer để đọc S11. Để có Gain và Pattern, xuất FFS cùng lần chạy. Trong Reports chọn JSON hoặc .setup.json, S11 và FFS tương ứng.

## Giới hạn kiểm thử

Đã kiểm thử Python, giao diện ngoài màn hình, cấu trúc lệnh VBA và quy trình với đối tượng CST giả lập. Cần xác nhận trên Windows với CST thật, đặc biệt là mô hình Copper, mesh của dây nhỏ và tiếp xúc port. Chưa xác nhận đặc tính RF bằng solver.
