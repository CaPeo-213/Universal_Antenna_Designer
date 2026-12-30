# UAD 1.8.2 · Anten phân cực kép

Giải nén riêng. Trong môi trường Python 3.9 x64 đã kích hoạt, tại thư mục chứa main.py chạy

    python -m pip install -r requirements.txt
    python main.py

Mở RF nâng cao → Anten phân cực kép… Chọn Cross Dipole hoặc Dual Patch. Tần số mặc định 3,6–4 GHz với monitor 3,8 GHz. Kích thước tính bằng mm. Trục chính +Z, P1 theo +45° và P2 theo −45° so với X. Đây là hướng thiết kế danh định, cần kiểm tra bằng trường xa.

- Dipole gồm hai cặp tay PEC ở hai cao độ, chiều dài ban đầu 0,475 λ₀, reflector vuông và bốn vách. Đặt chiều cao vách bằng 0 để bỏ. Đoạn λ/4 có Z = √(Z cổng × R tải), chiều dài λ₀/(4√ε hiệu dụng). Đây chỉ là ước tính phối hợp tại F₀ cho tải thuần trở. Hai cổng cân bằng lý tưởng cấp trực tiếp qua khe. Chưa mô hình hóa balun, cáp hay dòng common-mode.
- Patch vuông xoay 45°, hai điểm cấp xuyên đế lý tưởng từ ground tới patch. Mặc định εr 4,3, tan δ 0,02 và h 0,762 mm. Thay đổi tỉ lệ cạnh và độ lệch cấp để tinh chỉnh. Mẫu dùng PEC, chưa có đầu nối thực.
- Xuất JSON + VBA tạo dual.json, dual.bas và ports.csv (hai dòng theo thứ tự P1, P2). Mở JSON để khôi phục. Tạo CST gửi lệnh tới dự án mới, chưa chạy solver. Kiểm tra đơn vị, hình học và cổng, chạy đủ hai kích thích rồi lưu. Dùng MIMO / Touchstone để đọc dự án hoặc .s2p.
- Xuất riêng trường xa P1, P2 từ CST dạng ASCII FFS 3.0 toàn cầu, hệ trục toàn cục, cùng tần số, lưới đều có φ 0° và 180°. Mở 2 file FFS theo đúng thứ tự. Dùng danh sách tần số và Xuất chỉ số CSV cho tất cả tần số. Kết quả FFS độc lập với thay đổi mô hình cho đến khi mô phỏng và nạp lại.
- Thử với assets/demo/dual182/P45.ffs và M45.ffs. Dữ liệu tổng hợp dùng kiểm tra phép tính tại 3,8 GHz. HPBW 64°, F/B 24 dB và XPD 20 dB. Không dùng dữ liệu mẫu để đánh giá thiết kế thực.

## Quy ước

Cắt XZ với góc âm ở φ 180°, góc dương ở φ 0°. Chiếu Ludwig-3 cho góc α = ±45°, co = Eθ cos(α−φ) + Eφ sin(α−φ), cross = −Eθ sin(α−φ) + Eφ cos(α−φ). Đồ thị chuẩn hóa theo đỉnh co-pol toàn lát cắt từng cổng. XPD là chênh lệch co và cross theo dB tại cùng góc. HPBW nội suy hai điểm nửa công suất gần đỉnh co-pol bán cầu trước, NaN nếu thiếu giao điểm. F/B so với hướng đối diện đỉnh trên cùng lát cắt. Các giá trị này không đại diện cho toàn bộ mặt cầu.

Kiểm tra bằng python -m unittest tests.test_dual182 -v. Đã thử Linux Qt offscreen, chưa thử solver CST hoặc GPU thực.
