# UAD 1.8.1 · Phân tích MIMO

Giải nén riêng, giữ nguyên dự án cũ. Trong PowerShell tại thư mục có main.py, kích hoạt môi trường Python 3.9 x64 của UAD rồi chạy

    python -m pip install -r requirements.txt
    python main.py

## Thử nhanh

Vào RF nâng cao → Phân tích MIMO • CST / Touchstone… → Mở Touchstone… và chọn assets/demo/mimo181/synthetic/network.s4p. Đây là dữ liệu tổng hợp 4 cổng, 41 điểm từ 3,6 đến 4 GHz. Chọn P1/P2, để pha trống và so với metrics.csv cùng thư mục. Thử nhập 0,90,180,270 rồi bấm Tính lại. Chỉ TARC phụ thuộc bộ pha này. Xem đồ thị S và ma trận cách ly thấp nhất trong toàn dải. Đổi ngưỡng theo yêu cầu kỹ thuật. Kết luận áp dụng cho cặp đang chọn và TARC toàn mạng.

## Thiết kế và lấy kết quả

1. RF nâng cao → MIMO Designer… Chọn một trong 70 mẫu của thư viện đi kèm hoặc Nhập anten JSON… với thiết kế UAD được hỗ trợ. Mỗi mảng dùng một mẫu lặp lại ở 2–16 vị trí. Kiểm tra kích thước và khoảng cách để tránh giao nhau. Cross dipole có hai cổng mỗi vị trí, lần lượt +45° và −45°. Hai phần tử tương ứng P1/P2 và P3/P4. So P1/P3 để xem hai phần tử cùng phân cực.
2. Chạy tất cả kích thích cổng trong CST. Lưu dự án kèm kết quả. Trong Phân tích MIMO…, chọn đơn vị trục tần số, Z tham chiếu thực chung và Run ID (−1 dùng mặc định). Bấm Đọc dự án CST hiện tại nếu UAD đang quản lý dự án hoặc Mở .cst… để chọn bản lưu. Sau khi thay đổi thông số đọc, mở lại dự án trong bộ phân tích. Cần cst.results trong đường dẫn API của config/cst_config.yaml. Bộ đọc truy vấn kết quả đã lưu, không phát lệnh chạy solver.
3. Cần đủ S phức tại 1D Results → S-Parameters, đánh số từ 1 liên tục, một mode mỗi cổng, chung lưới tần số. Nếu thiếu trace, kiểm tra kích thích và Run ID. Có thể xuất ma trận S từ CST ra Touchstone rồi mở trong UAD. Hỗ trợ .s2p đến .s32p và .ts dạng S single-ended RI, MA, DB có cùng Z thực. Dữ liệu chỉ có biên độ dB không đủ.
4. Xuất CSV + Touchstone… tạo thư mục mới gồm metrics.csv cho mọi cặp, settings.json lưu nguồn, pha và trở kháng, network.sNp dạng GHz RI.

## Cách đọc

Đặt G = I − SᴴS. ECC(i,j) = |Gij|²/(Gii Gjj). DG theo quy ước 10√(1−ECC²) dB. MEG(i) = 10 log₁₀(Gii/2) dB. Đây là ước lượng từ S với giả định tổn hao tiêu tán nhỏ, môi trường đẳng hướng và không phân cực. Với FR-4 tổn hao đáng kể, nên đối chiếu trường xa phức từng cổng và hiệu suất bức xạ. Các điểm vi phạm thụ động hoặc công suất nhận bằng không có thể xuất NaN.

TARC = 20 log₁₀(‖Sa‖₂/‖a‖₂) dB, các cổng có biên độ kích thích bằng nhau. Pha trống tương ứng đồng pha. Sàn hiển thị biên độ là −300 dB. TARC chỉ phản ánh bộ pha đã chọn.

## Kiểm tra

    python -m unittest tests.test_mimo181 tests.test_mimo180 tests.test_array130 tests.test_gpu162 tests.test_gpu160 -v

Đã thử ngoại tuyến trên Linux, Python 3.12, Qt offscreen. Kiểm tra tạo macro hai phần tử cho 70 mẫu, chưa xác nhận hình học bằng solver. API CST dùng đối tượng giả lập. Cần đối chiếu trên Windows với cùng Run ID, số cổng, đơn vị và trở kháng giữa .cst và Touchstone.
