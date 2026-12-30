# UAD 0.7.3 • Cài đặt chung

## Thiết lập một lần

Vào **Thiết kế → Thiết lập mô phỏng** hoặc **Thiết kế → Auto Design… → Tính và chọn anten → Optimize in CST…**. Các cửa sổ dùng chung lựa chọn trong tệp .uad.ini ở thư mục dự án. Mở lại cửa sổ để nhận lựa chọn mới. Mỗi thư mục dự án có bộ tùy chọn riêng. Khi chuyển phiên bản, giữ cấu hình CST và sao lưu thư viện vật liệu cũ. Muốn dùng tiếp dữ liệu riêng, chuyển các mục tự tạo trong config/materials.json sang bản mới, tránh ghi đè mục mặc định.

| Tùy chọn | Quy tắc |
|---|---|
| GPU và số GPU | Mặc định tắt. Bật để yêu cầu CST chạy batch, chọn 1 nếu máy có một GPU. Bỏ chọn để dùng API với mặc định CST. |
| Ô / bước sóng, Mesh cells tối đa | Cùng thuật toán kiểm tra giới hạn trước solver. Để tự động và không giới hạn để dùng mặc định CST. |
| Mesh.Update | Cập nhật lưới mặc định. Khi đặt mật độ hoặc trần ô, bộ kiểm tra đã thực hiện cập nhật. |
| Cổng và feed x/R | Trở kháng cổng rời đồng bộ. Chỉ patch tròn dùng x/R. Đổi trở kháng cổng không tự tính lại đường microstrip 50 Ω. |
| Farfield | Nhập GHz cách nhau bằng dấu phẩy. Nhớ theo f₀ nếu tất cả tần số nằm trong dải mới. Tối ưu luôn thêm f₀ để lấy gain, tổng tối đa 20 monitor. |
| Kim loại | Chọn trong trình thiết kế, Simulation Setup hoặc Optimize in CST. Lựa chọn mới áp dụng cho các thiết kế mới. Mở JSON ưu tiên dữ liệu trong tệp. |
| Điện môi | Chỉ bật ở mẫu có đế. Tên trong thư viện đi kèm εr và tanδ. Kích thước tự động tính lại khi đổi đế. Mẫu khóa kích thước giữ hình học thủ công. |

Dải tần lấy theo thiết kế. Thời lượng, số lượt, bước tìm kiếm, sai số và VSWR chỉ có trong tối ưu. Các màn hình chỉ dựng hình không chạy solver nên không có nút GPU.

## Simulation Setup

![Simulation Setup](Simulation_073.png)

Sau khi nạp JSON, thay đổi vật liệu ở đây chỉ sửa bản đang dùng để dựng CST. File JSON gốc được giữ nguyên. Thiết lập mesh tùy chỉnh được lưu trong thư mục cùng tên dự án có đuôi .mesh. Sau khi dựng, kiểm tra cổng và lưới trước khi xác nhận chạy.

## Optimize in CST

![Optimize in CST](Optimizer_073.png)

UAD lưu lựa chọn vào job.json và seed.json từng phiên. Khi bật GPU, mỗi lượt lưu, đóng dự án, gọi CST Design Environment với -withgpu=N, chờ tiến trình kết thúc rồi mở lại dự án để đọc kết quả. Nếu tiến trình trả lỗi, UAD dừng và giữ các lượt hợp lệ. Kiểm tra antenna.gpu.jsonl và nhật ký solver trong CST để biết yêu cầu GPU và thiết bị thực dùng. Mã thoát 0 chưa xác nhận GPU hoạt động. Hãy thử một lượt trước khi chạy dài. Chưa thử trên CST 2024 thật.

## Vật liệu

Mở Thiết kế → Material Manager để quản lý điện môi và chất dẫn. Khi thêm chất dẫn, nhập σ theo S/m. Mở lại trình thiết kế để nạp danh sách. Sáu lựa chọn tích hợp là PEC, Copper, Aluminum, Silver, Gold và Brass. Mẫu fractal, patch khe, PDF và macro xuất ra sử dụng lựa chọn kim loại khi dựng hình. Tên kim loại tự tạo được thay bằng mã an toàn trong VBA. Khi di chuyển dự án, cần mang theo dữ liệu vật liệu tự tạo. Với JSON mới có lưu σ, nếu thông số này khác thư viện, hãy khôi phục vật liệu gốc trước khi mở.

Mẫu lấy từ PDF ưu tiên dữ liệu bài báo hoặc thiết kế đã lưu. Kiểm tra lại độ dày đế, lớp kim loại và nhấn Update preview sau khi thay đổi. Để kiểm tra nhanh cơ chế đồng bộ, chạy python -m unittest tests.test_shared_settings -v.
