# UAD 1.8.6 • Coupler & Balun Designer

Giải nén riêng, chạy theo README chính với Python 3.9 x64. Chạy `python main.py` và mở **RF nâng cao → Coupler & Balun Designer…**. Sáu mẫu có sẵn trong [assets/demo/coupler186](../../assets/demo/coupler186). Chọn **Mở thiết kế…** và mở circuit.json. Mỗi thư mục còn có hình PCB, bảng kích thước, tọa độ cổng và macro BAS.

## Chọn mạch

Mặc định 4,2 GHz, 50 Ω, εr = 3,55, tanδ = 0,0027, đế 0,508 mm và đồng 0,035 mm. P1 là đầu vào. P2 và P3 là hai đầu ra.

| Mẫu | Đặc điểm | Điều chỉnh |
|---|---|---|
| Branch-line | P4 cách ly danh định, mục tiêu lệch pha 90° | W nhánh ngang, L ngang, khoảng cách hai nhánh. Nhánh đứng dùng W cổng |
| Rat-race | P1 hiệu, P4 tổng | L là 1/6 chu vi tại tâm đường đồng |
| Ghép cạnh | P2 truyền, P3 ghép gần, P4 xa | Khe mép đồng, W và L hai đường song song |
| Balun rat-race | Tải từ nút tổng xuống mass | R mặc định bằng Z cổng |
| Balun chữ T | Hai nhánh biến đổi trở kháng, P3 thêm đường trễ | Khoảng cách hai nhánh và chiều dài tăng thêm |
| Balun Wilkinson | Điện trở giữa hai đầu nhánh trước đường trễ P3 | R mặc định bằng 2Z cổng |

Ba balun là mạng tạo hai tín hiệu ngược pha danh định với từng đầu ra tham chiếu mass. Khi nối tải vi sai cần kiểm tra cả thành phần đồng pha và trở kháng tải. Các mẫu này không cung cấp cách ly điện một chiều.

## Dựng và kiểm tra

1. Chọn điện môi từ thư viện hoặc nhập εr và tanδ. Chọn kim loại dùng chung cho đường dẫn và mass, đặt chiều dày. Các kích thước tính bằng mm. Đặt thông số tinh chỉnh bằng 0 để tự tính. Khe ghép cạnh phải nhập số dương.
2. Kiểm tra hình và thứ tự cổng. Giá trị tự tính sử dụng mô hình đường vi dải đơn, đoạn một phần tư bước sóng và trễ thêm nửa bước sóng dẫn. Mẫu ghép cạnh chưa tổng hợp mode chẵn/lẻ theo độ ghép dB. Cần tinh chỉnh bằng EM cho khe, góc gấp, cổng và tải.
3. Kết nối CST 2024 từ UAD. Nhấn **Dựng trên CST 2024…**, chọn tên .cst mới. Lệnh dựng tạo hình, vật liệu, cổng rời rạc, tải nếu có và dải 0,65–1,35 lần f₀. Kiểm tra History, mặt tiếp xúc, chiều cổng, điều kiện biên và lưới trước khi chạy solver trong CST. Có thể dùng circuit.bas trong dự án trống thay cho nút dựng. Không chạy cả hai cách trên một mô hình.
4. Lưu dự án có đủ ma trận S. Trong UAD chọn đúng mẫu, đơn vị và Run ID nếu đọc CST, rồi nhấn **Đọc .cst / .s3p / .s4p…**. Nếu không có API kết quả CST, xuất Touchstone 3 hoặc 4 cổng với cùng thứ tự. Kiểm tra Z tham chiếu. Biên độ so sánh bằng 20 log₁₀(|S21|/|S31|), pha bằng arg(S31 × liên hợp S21) trong khoảng ±180°. Hai biên +180° và −180° tương đương. Điểm có biên độ quá nhỏ được bỏ trống.
5. **Xuất mẫu…** lưu thêm curves.png và results.csv nếu đã mở dữ liệu. Thay đổi thiết kế sẽ xóa đồ thị cũ khỏi màn hình.

## Balun anten trạm gốc ±45°

Trong **RF nâng cao → Mảng nâng cao**, mở kích thước anten trạm gốc, thẻ Balun. Với thiết kế cũ, đặt **Khe đặt tay** bằng 0 và bỏ chọn **Rãnh thẳng để lắp trượt**. Đặt **Hở mỗi bên rãnh** bằng 0 khi muốn kiểm tra khớp lý tưởng. Dựng lại sang dự án mới. Tệp .cst cũ không tự cập nhật.

Rãnh thân đặt đối xứng quanh tâm PCB, bề rộng bằng chiều dày PCB cộng hai lần độ hở. Hốc một phía chỉ mở thêm tại thanh ngang chữ U của PCB đối diện. Với PCB 0,8 mm, đồng 0,035 mm và độ hở 0, thân rãnh rộng 0,8 mm, tại đồng rộng 0,835 mm. Hai mép gặp nhau ở Z = 19,75 mm khi chiều cao là 23,5 mm và độ sâu ghép là 3,75 mm. Vết phân cách hai khối vẫn có thể hiện trong CST. Kiểm tra bằng mặt cắt vuông góc, ẩn đường biên khi cần.

Rãnh bậc mô tả vị trí sau lắp. Đồng có thể vướng khi trượt hai PCB đã phủ đồng vào nhau. Với nguyên mẫu thực, dùng rãnh thẳng, chọn dung sai theo nhà gia công và kiểm tra đường lắp. Khe đặt tay khác 0 cũng chọn rãnh thẳng. Auto Cut xử lý tai PCB xuyên radiator riêng.

Kiểm thử bằng `python -m unittest tests.test_coupler186 tests.test_fit1851 -v`. Kiểm thử gửi lệnh dùng CST giả lập. Chưa xác nhận thực thi trên CST 2024 hoặc đo mạch thật.
