# UAD 1.8.9 • RF Workbench

Giải nén vào thư mục mới. Dùng môi trường Python của v1.8.8 hoặc cài theo README chính. Chạy `python main.py`, mở **RF nâng cao → RF Workbench…** hoặc dùng nút **RF Workbench…** trong thẻ Thiết kế. Phóng to cửa sổ để xem đồ thị và bảng cạnh nhau.

![Trình mô phỏng mạch trong RF Workbench](circuit.png)

## Làm việc trong một cửa sổ

| Nhóm | Công cụ |
|---|---|
| Mạch RF | Mô phỏng mạch, Bộ lọc RF, Phối hợp trở kháng, Bộ chia công suất, Coupler / Balun |
| Anten | Mảng ±45°, Mạng cấp 1×8, Phân cực kép, Thiết kế MIMO |
| Phân tích | Mạng nhiều cổng, Chỉ số MIMO |
| Thư viện | Vật liệu |

Cột trái giữ từng trang đã mở trong bộ nhớ. Nút **Về UAD** ẩn Workbench. Mở lại trong cùng lần chạy để tiếp tục. Các công cụ mở riêng từ menu cũ có trạng thái riêng. Khi thoát hẳn UAD, cấu hình chưa xuất sẽ mất. Trình chỉnh kích thước, tối ưu, cấu hình GPU, bộ lọc vi dải và hộp thoại chọn file vẫn mở theo chức năng riêng.

## Ba quy trình thực hành

### 1. Thiết kế bộ lọc và đối chiếu mạch

1. Mở **Bộ lọc RF**, chỉnh dải và bậc, áp dụng bảng linh kiện nếu vừa sửa.
2. Chọn **Ghi kết quả vào phiên** để lưu đáp ứng LC lý tưởng. Chọn **Chuyển sang mô phỏng mạch** và xác nhận nếu thay cấu hình mạch đang mở.
3. Các nhánh L/C được đưa vào mạch hai cổng theo thứ tự ban đầu. Lúc chuyển, mô hình nhanh bỏ qua pad và các đoạn vào/ra. Lưới quét tuyến tính có thể khác lưới ban đầu. Chọn lại PCB, vật liệu, kích thước pad, khe rồi bật phần đường nối khi cần.
4. Chọn mạng LC đã ghi trên thanh trên cùng, bấm **Dùng dữ liệu đã chọn** để xem nét đứt đối chiếu. Cần cùng Z tham chiếu. Nhấn **Phân tích ngay** để chuyển ma trận mạch vừa tính sang bộ phân tích.
5. Với bộ chia, **Phân tích ngay** lấy đáp ứng Wilkinson lý tưởng. **Ghi file đối chiếu** lấy dữ liệu ba cổng đã mở. Với Coupler / Balun cần nạp đúng kết quả ba hoặc bốn cổng. Chương trình không tự tạo dữ liệu đo.

### 2. Anten trạm gốc và mạng cấp

Mở **Mảng ±45°**, chọn **1 × 8**, chỉnh kích thước, tính lại và áp dụng bảng nếu cần. Nhấn **Đưa mảng sang mạng cấp**. Công cụ chuyển hình học, khoảng cách, tần số và Z. Mạng cấp mặc định chia đều và không sao chép trọng số quét búp. Chọn **Xem mảng trong trình thiết kế** để xem lại cấu hình anten. Chỉ thay trang thiết kế đang mở sau khi xác nhận.

Nút **Kết nối CST** dùng phiên của UAD. Dựng bằng nút trong trang tương ứng, kiểm tra cổng, vật liệu và lưới trong CST rồi chạy solver và lưu. Nút **Đọc CST** dùng đơn vị, Run ID và Z gốc đang chọn trong trang Mạng nhiều cổng. Nếu cần, vào trang đó trước để đặt các giá trị. Máy thiếu cst.results có thể mở Touchstone.

### 3. Kiểm tra 16 cổng và tách cặp

![Mạng 16 cổng tổng hợp](network.png)

1. Bấm **Mở bộ / Touchstone…**, chọn [network.s16p](../../assets/demo/multiport188/network.s16p). Đây là mẫu tổng hợp từ Python. Mảng có mạng cấp hai đầu vào chỉ cung cấp hai cổng ngoài. Muốn đánh giá riêng từng phần tử phải dùng mô phỏng các cổng độc lập.
2. Chọn dải, Z và bấm **Áp dụng dải và Z**. Chọn cổng vào 1, ra 2, rồi **Tách cặp vào phiên**. Cổng 1 mới là cổng vào đã chọn. Cổng 2 mới là cổng ra đã chọn. Tải tùy chỉnh chỉ áp dụng cho các cổng ẩn khi tách.
3. **→ Mạng** và **→ MIMO** dùng mục đang chọn trên thanh kết quả. **Mạng đang xem → MIMO** dùng toàn mạng sau khi áp dụng dải và Z. Chỉ diễn giải ECC, DG, TARC và MEG cho hệ anten phù hợp. Tham khảo giới hạn trong [hướng dẫn MIMO](../mimo181/README.md).
4. **Phối hợp cổng vào** lấy trở kháng từ Sjj, với các cổng khác phối hợp theo Z phân tích. Cần tối thiểu hai tần số khác nhau, tần số dương và phần thực của tải dương. Khi chuyển linh kiện phối hợp sang mạch hai cổng, tải anten không tự được đưa vào sơ đồ.

## Lưu và khôi phục

- **Ghi kết quả vào phiên** thêm một ma trận S. Chọn mục để gửi cho công cụ đích. **Bỏ mục** chỉ xóa khỏi danh sách trong bộ nhớ.
- **Lưu bộ kết quả** tạo thư mục mới gồm results.json và các file network_*.sNp. Giữ chúng cùng nhau. **Mở bộ / Touchstone…** chọn results.json để nạp lại hoặc chọn nhiều file Touchstone. Bộ kết quả lưu ma trận S và nguồn dữ liệu, không lưu toàn bộ trạng thái GUI, hình học hoặc dự án CST. Dùng nút xuất riêng trong từng trang để giữ thiết kế.
- Tên nguồn trong results.json có thể chứa đường dẫn cục bộ. Kiểm tra trước khi chia sẻ.
- Khi thêm vật liệu, rời thẻ Vật liệu để cập nhật các danh sách RF dùng chung. Chọn lại vật liệu để nạp thông số vừa sửa.
- **Tính toán / GPU** mở cấu hình của UAD. Khả năng tăng tốc phụ thuộc từng mô hình và solver.

Kiểm thử bằng `python -m unittest tests.test_workbench189 -v`. Các kiểm tra chuyển ma trận và giao diện chạy độc lập với CST. Cần xác minh dựng và đọc dự án thực trên máy Windows có CST 2024.
