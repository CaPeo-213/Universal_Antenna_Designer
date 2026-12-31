# UAD 1.8.8 • Phân tích mạng nhiều cổng

Mở **RF nâng cao → Phân tích mạng nhiều cổng…**. Cửa sổ khởi động với [mạng mẫu 16 cổng](../../assets/demo/multiport188/network.s16p) tổng hợp trong Python, 3,6–4 GHz. Mẫu dùng để học thao tác. Dữ liệu này chưa qua solver hoặc đo thực tế.

![Bản đồ mẫu](../../assets/demo/multiport188/map.png)

## Đọc dữ liệu thực

- **Mở Touchstone** nhận .s2p tới .s32p và .ts dạng single-ended. Cần cùng trở kháng tham chiếu thực dương ở mọi cổng và mọi tần số.
- **Mở CST** đọc ma trận S từ dự án .cst đã lưu qua cst.results. Chọn đơn vị trục, Run ID và Z gốc CST trước khi mở. Z gốc do người dùng nhập. Cần đủ các trace phức trên cùng lưới tần số với một mode mỗi cổng, đánh số liên tiếp từ 1. Khi thiếu API hoặc trace hãy xuất Touchstone đầy đủ từ CST.
- Với anten 1×8 có hai phân cực và cổng độc lập, đối chiếu thứ tự P45, M45 từng phần tử trong ports.csv. Mạng cấp vật lý hai đầu vào chỉ cho ma trận hai cổng tại đầu vào. Không thể suy ra 16 cổng phần tử từ .s2p đó.
- Đặt dải theo GHz và Z phân tích rồi bấm **Áp dụng dải và Z**. Mỗi lần đổi đều tính từ dữ liệu gốc. Nút **Khôi phục** nạp lại toàn dải và Z ban đầu. Bộ phân tích chỉ đọc dữ liệu, không sửa dự án CST hay khởi động solver.

## Tìm đường ghép mạnh

1. Chọn **Mẫu 1×8**, đặt mốc 3,8 GHz. Bản đồ dùng hàng là cổng ra i, cột là cổng kích j. S(i,j) là sóng ra i trên sóng tới j. Mốc lấy điểm gần nhất trong dải, không nội suy. Màu giới hạn từ −65 đến 0 dB. Đồ thị và CSV giữ giá trị ngoài thang màu.
2. Bấm ô hàng 2 cột 1 để xem S(2,1). Với mẫu ban đầu, tại 3,8 GHz giá trị xấp xỉ −26,558 dB, trễ nhóm 0,48 ns. Nhấp trên đồ thị để đổi mốc. Pha được tháo quấn theo từng đoạn có tín hiệu. Trễ nhóm tính từ đạo hàm pha theo tần số. Lưới quá thưa có thể làm sai trễ. Ở điểm có biên độ ≤ 1e−12, pha và trễ được bỏ trống. Trễ cần ít nhất hai điểm liên tiếp.
3. **Tổng hợp theo cổng** hiển thị RL nhỏ nhất, VSWR lớn nhất và đường truyền ngoài đường chéo mạnh nhất trên các điểm trong dải. Nhấp đúp một hàng để chọn đường đó tại tần số cực đại. RL dùng dấu dương cho phản xạ dưới 0 dB. VSWR không xác định khi độ lớn phản xạ trên 1. Đường mạnh nhất có thể là đường truyền mong muốn của coupler hoặc bộ chia.
4. Chọn S, Z (Ω) hoặc Y (S) rồi vào **Ma trận phức tại mốc**. Khi phép chuyển đổi suy biến, ứng dụng cảnh báo. Chỉ số σ lớn nhất trên 1 + 1e−7 báo khả năng vi phạm thụ động ở các điểm đã lấy mẫu. max |Sij − Sji| là độ lệch thuận nghịch tuyến tính.
5. Để tách .s2p, chọn hai cổng khác nhau. P1 mới là cổng vào, P2 mới là cổng ra. Các cổng ẩn mặc định phối hợp theo Z phân tích. Bật tải để gắn cùng một điện trở cho mọi cổng ẩn, 0 Ω là ngắn mạch. Đường cam là kết quả khi đóng tải. Bản đồ và bảng vẫn thuộc mạng đầy đủ. Không có ảnh hưởng của tải cổng ẩn với mạng hai cổng.

## Xuất kết quả

**Xuất kết quả** tạo thư mục mới gồm network.sNp đã giới hạn dải và đổi Z, pair.s2p khi chọn hai cổng khác nhau, ports.csv, matrix.csv, Z.csv, Y.csv, trace.csv, analysis.json và hai ảnh. Ma trận suy biến có tệp cảnh báo thay cho CSV tương ứng. trace.csv là đường gốc của mạng đầy đủ sau khi áp dụng dải và Z. Mở pair.s2p để phân tích riêng mạng đã đóng tải. Không dùng kết quả của mẫu để kết luận chất lượng anten thực.

Kiểm thử từ thư mục chứa main.py bằng `python -m unittest tests.test_multiport188 tests.test_mimo181 -v`.
