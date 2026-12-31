# UAD 1.8.7.1 • Thân balun, tai và khe radiator

Giải nén riêng. Dùng môi trường Python của UAD 1.8.7, mở thư mục chứa main.py và chạy `python main.py`. Xác nhận tiêu đề trình thiết kế mảng hiện 1.8.7.1. Dự án CST đã dựng và macro cũ giữ nguyên hình học cũ.

## Dựng thử trên CST 2024

1. Kết nối CST. Mở **RF nâng cao → Mảng nâng cao • Anten trạm gốc ±45°… → Mở array.json…**.
2. Nạp [anten đơn](../../assets/demo/fit1871/1x1/array.json) hoặc [mảng 1×8](../../assets/demo/fit1871/1x8/array.json). Nếu dùng mạng cấp, mở [feed.json](../../assets/demo/fit1871/feed/feed.json) trong module mạng cấp. Cả ba mẫu đều có Auto Cut. Mẫu lịch sử có thể tắt tùy chọn này.
3. Trong **Kích thước / Vật liệu → Balun**, bật **Auto Cut** khi cần tai xuyên tấm. Xem **4 tai và lỗ radiator**. Màu lam là thân ngay dưới mặt ghép, lục là tai và cam là phần hở. Giữ khe đặt tay bằng 0 để rãnh giao giữa hai thân PCB tự tính. Thông số hở mỗi bên của tai độc lập với khe giữa hai thân.
4. Áp dụng rồi dựng vào dự án .cst mới. Cũng có thể chạy array.bas hoặc feed.bas trong một dự án trống riêng. Không dựng hai lần vào cùng dự án.
5. Kiểm tra History. Các khối tạm Slice được cộng thành thân và đồng. B13/B14 ghép vào B5, B15/B16 ghép vào B9 từng phần tử. Sau khi cộng, không cần thấy B13–B16 là các khối độc lập. Tên khối có tiền tố E1 đến E8.
6. Chọn hướng nhìn vuông góc XY, ẩn cổng và đồng. Với mẫu mặc định, so sánh mặt cắt Z = 23,49 mm ngay dưới tai và Z = 23,935 mm giữa đế radiator. Kiểm tra thêm lát cắt vuông góc qua tâm tai trong balun_fit.csv. Hai cạnh bên của thân phải thẳng với tai theo chiều dày PCB. Khe có phần hở đều 0,08 mm mỗi bên và tai dày 0,8 mm. Đổi mặt cắt theo kích thước nếu đã tùy chỉnh.

![Các mặt tiếp xúc trong UAD](../../assets/demo/fit1871/fit.png)

## Cách dựng và kiểm tra

Phiên bản trước dùng hệ trục đùn đứng cho thân, còn tai và lỗ nằm trong XY. Từ bản này, UAD chia biên dạng đứng thành các dải theo cao độ, dựng tất cả bằng XY theo chiều +Z và cộng từng phần tiếp xúc. Mã giữ nguyên lớp đồng ở hai phía, đường chữ U, rãnh bậc hoặc thẳng và tọa độ cổng. Không có phép dịch cố định theo ảnh.

Trước khi gửi, UAD kiểm tra giao thể tích hai balun và đọc lại tọa độ trong lệnh CST. Khi bật Auto Cut, xuất mẫu kèm balun_fit.csv. Các cột x_mm và y_mm là tâm tai, body_delta_mm là độ lệch ngang của tâm tai so với mặt giữa thân, hole_delta_mm là khoảng cách giữa tâm tai và tâm lỗ. Ngưỡng 1e-7 mm chỉ áp dụng cho phép kiểm số học, không phải dung sai gia công. Sai lệch nhỏ ở mức làm tròn được ghi nguyên giá trị.

Chạy `python -m unittest tests.test_balun1871 -v`. Bộ kiểm thử gồm ba kiểu radiator, PCB 0,762 / 0,8 / 1,6 mm, kiểm tra thể tích, trường hợp tắt Auto Cut và thử dịch sai 0,8 mm. Kiểm thử chạy trên dữ liệu lệnh và API giả lập. Chưa chạy trực tiếp trên CST 2024. Nếu History báo lỗi, đối chiếu bước đầu tiên lỗi và tên khối với macro cùng mẫu.
