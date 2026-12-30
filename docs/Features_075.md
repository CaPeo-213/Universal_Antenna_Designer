# UAD 0.7.5 • Tối ưu từng chi tiết trên anten phẳng tái tạo từ PDF

![Bảng đề xuất trên mẫu có 12 chi tiết](Features_075.png)

## Chạy thử

1. Cài theo README.md trong thư mục riêng. Không cần thư viện mới so với 0.7.4.
2. Vào **Thiết kế → Thư viện anten → Optimize design JSON / PDF…**, mở `assets/demo/pdf_feed_074.json`. Với bài báo mới, hiệu chuẩn kích thước rồi dùng **Nghiên cứu → Mở mô hình dựng lại… → Update preview → Optimize in CST…**.
3. Kiểm tra mặt kim loại và mặt đất. Xác nhận tiếp điểm trên đường cấp. Mẫu có ground đầy đủ, chọn một điểm giữa dải hẹp bên trái gần đầu ngoài. Cổng khe cần hai điểm trên hai vùng dẫn tách rời.
4. Đặt **Giới hạn ± (%)** trước khi mở **Chi tiết PDF…**. Trên mẫu, chọn 25% để thử cả hai rãnh 5 px. Mỗi ô ghi thay đổi tối thiểu cho 1 px. Tại giới hạn mặc định 12%, có thể thử F01 theo Y và S01 theo X. Chọn dòng để tô viền vàng. Dùng kính lúp để kiểm tra. Ô mờ có bước vượt giới hạn.
5. Bấm **Áp dụng**. Các trục toàn hình bị khóa khi có biến cục bộ. **Bỏ hết → Áp dụng** để quay lại toàn hình. Có thể chạy hai phiên nối tiếp bằng cách mở lại best_design.json. Mã chi tiết được nhận dạng lại theo hình mới.
6. Kiểm tra S11, VSWR, gain, vật liệu, GPU, mesh, thời gian và số lượt. Bắt đầu tối ưu trên máy đã cấu hình CST. Mỗi phiên thử hình gốc trước, sau đó lần lượt thử từng biến theo hai hướng từ phương án tốt nhất. Với 4 biến nên dành ít nhất 9 lượt cho vòng đầu. Nếu hình gốc đã đạt, chương trình dừng ngay. Giới hạn 100 lượt nên chia nhóm với bản vẽ nhiều chi tiết.

## Cách đọc kết quả

- F là dải thẳng có tiếp điểm, B là nhánh dẫn, N là rãnh hở, S là khe kín, I là miếng dẫn rời. Các nhãn là đề xuất hình học. Kiểm tra trước khi chọn.
- X là bề ngang và Y là bề dọc hộp bao theo ảnh. Với dải đứng, Y là chiều dài. Dải giữ đầu nối, rãnh giữ miệng, khe kín và miếng rời co giãn quanh tâm trên lưới pixel. Tiếp điểm trên phần thay đổi được ánh xạ theo tỷ lệ. Các cạnh chung có thể làm thay đổi khoảng hở lân cận.
- Trong thư mục optimization/opt_…, features.json lưu hình gốc từng chi tiết bằng tọa độ pixel tương đối, tỷ lệ mm/px và biến. history.csv ghi kích thước đã làm tròn theo pixel, chỉ tiêu và điểm từng lượt. best.json chỉ tới lượt tốt nhất. best_design.json lưu hình đã chỉnh và tọa độ cổng. Mở lại trong UAD để kiểm tra. Kết quả tốt nhất vẫn có thể chưa đạt mục tiêu.
- rejected.jsonl xuất hiện khi có phương án hình học bị loại, chẳng hạn vượt vùng cắt, va chạm, thay đổi số vùng dẫn hoặc số lỗ, cổng không hợp lệ. Các phương án trùng bước pixel được bỏ qua trước khi gọi CST.

## Phạm vi

Nhận dạng dựa trên mặt nạ nhị phân, một lớp hoa văn, một cổng, đường cấp và nhánh thẳng theo trục trên vùng dẫn chính. Rãnh và nhánh cần rộng ít nhất 2 px, dài ít nhất 1,5 lần bề rộng. Khe kín và miếng dẫn rời từ 4 pixel diện tích. Biên dạng chữ L, U kín hoặc bất quy tắc được lấy mẫu lại toàn chi tiết, không tách từng đoạn gấp. Đường cong, đường chéo, nét chú thích, nhánh sát nhau, via và cấu trúc đa lớp cần kiểm tra thủ công. Nên dùng ảnh rõ, cắt bỏ chữ và chừa lề. Kiểm tra số vùng liên thông không đảm bảo mọi đặc tính điện từ hay khoảng cách chế tạo.

Chạy kiểm thử ngoại tuyến bằng `python -m unittest tests.test_local_features -v`. Bộ thử dùng dữ liệu RF giả lập cho thuật toán tìm kiếm. Cần xác minh kết quả điện từ, cổng, lưới và khả năng tăng tốc trên CST 2024 thực tế.
