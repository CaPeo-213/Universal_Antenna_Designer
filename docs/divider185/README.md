# UAD 1.8.5 · Power Divider Designer và Auto Cut

Giải nén vào thư mục riêng. Mở PowerShell trong thư mục chứa main.py với môi trường Python 3.9 x64 của UAD.

    python -m pip install -r requirements.txt
    python main.py

## Wilkinson 1 → 2

1. Vào RF nâng cao → Power Divider • Wilkinson… P1 là đầu vào, P2 nhánh trên, P3 nhánh dưới. Chọn 50/50, 60/40 hoặc 70/30. Các nút tỷ lệ đặt lại R, W và L tự động. Có thể nhập trực tiếp phần trăm công suất tới dành cho P2 và dùng phần còn lại cho P3. Để các ô tinh chỉnh bằng 0 khi đổi tỷ lệ nếu muốn tính lại cả hai nhánh.
2. Đặt f₀, Z chung ba cổng, εr, tan δ, h, t, chiều dài đầu cổng, khoảng cách tim hai nhánh và lề PCB. W và L đều tính bằng mm. L của mỗi nhánh là chiều dài tim gồm hai đoạn vuông góc từ nút chia đến điểm nối điện trở. Mỗi nhánh có thêm đoạn phối hợp tới tải Z. Bảng dưới hình hiển thị kích thước thực dùng dựng hình.
3. Mở Ma trận S để xem S11, S21, S31, S22, S33, S23. Chọn So sánh .s3p để chồng đường nét đứt của CST với cùng trở kháng tham chiếu và thứ tự cổng. Dải quét 0,65–1,35 lần f₀. Đồ thị lý tưởng bỏ qua tổn hao, ghép sóng, ảnh hưởng góc gấp, đầu nối, điện trở ký sinh và sai số chế tạo.
4. Cấu hình đường dẫn API như các bản trước. Nhấn Dựng trên CST 2024… và chọn tên .cst mới. UAD gửi lịch sử dựng PCB, mặt đất, đường đồng, ba cổng rời, điện trở tập trung Riso và cấu hình kích thích. Hoặc mở dự án Microwave Studio trống và chạy divider.bas. Chỉ dùng một cách trên cùng dự án. Kiểm tra Riso nằm giữa hai điểm trước các đoạn phối hợp, đúng điện trở, cổng, vật liệu và lưới. Chạy solver và xuất .s3p theo thứ tự P1, P2, P3.
5. Xuất mẫu… lưu divider.json, divider.bas, dimensions.json, ideal.s3p, pcb.png và curves.png. Thử thư mục assets/demo/divider185/50 hoặc 70. File ideal.s3p được tính từ mô hình mạch. Bản phát hành chưa có kết quả đo hay mô phỏng CST thực.

Với k = √(P3/P2), điện trở cách ly lý tưởng bằng Z(k + 1/k). Nhánh 2 dùng trở kháng Z√(k + k³) và đoạn phối hợp Z√k. Nhánh 3 thay k bằng 1/k. Chiều dài mỗi đoạn tự động là một phần tư bước sóng dẫn tại f₀. Ở 50 Ω, tỷ lệ 50/50 dùng 100 Ω và 70/30 dùng khoảng 109,109 Ω. Tỷ lệ nhập từ 5 đến 95% còn phụ thuộc đế và khả năng tổng hợp. Ví dụ 90/10 không tổng hợp được trên đế mặc định. Dưới 0,1 mm UAD cảnh báo để người thiết kế kiểm tra năng lực gia công. Đây là mô-đun độc lập. Mạng cấp 1×8 hiện tại vẫn chia chữ T.

## Auto Cut cho anten trạm gốc ±45°

RF nâng cao → Mảng nâng cao • Anten trạm gốc ±45°… → Đơn hoặc 1 × 8 → Sửa kích thước… → Balun. Bật Auto Cut • Tai xuyên radiator. Chỉnh rộng tai PCB, độ hở mỗi bên và chiều cao nhô khỏi mặt trên. Quan sát viền đỏ, áp dụng, kiểm tra mô hình và xuất lại. Thiết kế mới mở từ menu này bật sẵn Auto Cut. File cũ không có thông số Auto Cut mặc định giữ tiếp xúc phẳng.

Mỗi phần tử có bốn tai PCB xuyên tấm ngang. UAD tính hình chiếu theo hai trục balun, cộng độ hở ở mỗi cạnh, trừ phần giao khỏi lớp đế và cánh kim loại rồi phát lệnh Solid.Subtract trong CST. Từ chối khe vượt mép, giao nhau, tách cánh hoặc làm mất toàn bộ tiếp xúc tai đồng. Các giá trị gợi ý là rộng 1,6 mm, hở 0,08 mm mỗi bên, nhô 0,5 mm. Cần đối chiếu dung sai với nhà chế tạo và kiểm tra vùng hàn thực tế. Công cụ chỉ xử lý giao diện tai balun và radiator của mẫu station183, không tự sửa mọi vật thể bất kỳ trong file CST.

Ví dụ assets/demo/divider185/slots/array.json mở trong Mảng nâng cao. Tạo dự án độc lập 16 cổng hoặc chuyển sang Mạng cấp vật lý 1×8 để sử dụng cấu hình hai cổng. Hình học tai và khe đi theo thiết kế khi chuyển.

## Kiểm thử

    python -m unittest tests.test_divider185 -v

Đã thử ngoài CST trên Linux, Qt offscreen và API giả lập. Cần kiểm chứng trên Windows với CST Studio Suite 2024. Khi so với kết quả lý tưởng, nên kiểm tra đồng thời công suất hai đầu ra, cách ly và sai pha.
