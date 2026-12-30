# UAD 1.8.3 · Mảng trạm gốc phân cực kép

## Chạy thử

Giải nén ở thư mục riêng. Dùng môi trường Python 3.9 x64 của UAD trong PowerShell tại thư mục có main.py.

    python -m pip install -r requirements.txt
    python main.py

1. Mở RF nâng cao → Mảng nâng cao • Anten trạm gốc ±45°… Bản mặc định là 1 × 8. Chọn Đơn để thử phần tử trước. Hai nút đặt lại bước 48 mm, chiều dài reflector và trọng số từ tham số. Lưu thiết kế bằng Export trước khi đổi.
2. Chọn Sửa kích thước… để chỉnh radiator, balun và reflector. Đường màu xanh đậm và vùng màu cam là hai mặt đối diện PCB. Đổi kiểu E-slot, Bowtie hoặc Loop rồi áp dụng. Chỉnh dx, góc θ, φ, mặt cắt và phân bố Uniform, Taylor hoặc Chebyshev. Bấm Tính từ thông số. Muốn sửa từng cổng, dùng Cổng và trọng số → Áp dụng bảng.
3. Chọn Generate in CST… và tên .cst mới. UAD gửi lịch sử dựng hình qua API CST đã cấu hình trong config/cst_config.yaml. Cần CST 2024 trên Windows. Có thể dùng macro array.bas trong dự án Microwave Studio trống thay cho gửi trực tiếp. Tránh chạy cả hai cách trong cùng dự án.
4. Kiểm tra mặt tiếp xúc, cổng, mesh gần khe, monitor và đơn vị trong CST. Chạy từng kích thích để có ma trận S. Sau khi lưu, dùng RF nâng cao → Phân tích MIMO để đọc .cst hoặc .s2p / .s16p. Với FFS, dùng công cụ Anten phân cực kép của v1.8.2.
5. Mẫu có sẵn trong assets/demo/station183/1x1 và 1x8. Dùng Mở array.json… để khôi phục thiết kế. Mỗi thư mục có macro, danh sách cổng, lát cắt, chỉ số AF và sweep.csv.

## Kích thước và giả định

- Dựa trên hình người dùng gửi và tóm tắt tại https://link.springer.com/article/10.1007/s11276-022-02918-w . Radiator 36 × 32 mm, khe giữa 1 mm, khoét góc R2,8, khe E 4 × 6 mm, nét 0,5 mm. PCB balun 31,5 × 23,5 mm, nhịp đường U 9,9 và 8,85 mm. Mẫu cánh nơ và vòng là biến thể thiết kế riêng. Tham khảo hình thái tại https://doi.org/10.1155/2013/341563 và https://www.cambridge.org/core/journals/international-journal-of-microwave-and-wireless-technologies/article/broadband-dualpolarized-antenna-with-parasitic-elements-for-basestation-applications/A9800EF9DC6938EEEF30A77501F754EA
- Mô hình xấp xỉ. Vị trí và đường nối khe, tai tiếp xúc, mặt kim loại dưới radiator, hai đường U hở đầu, hình dáng cánh nối đất, độ sâu rãnh lắp và vị trí cổng được suy dựng. Dùng PEC dày 0,035 mm, đế chung 0,8 mm, εr 4,3, tan δ 0,02, khe lắp 1,1 mm và khe cổng 0,7 mm. Chưa mô hình hóa đầu SMA, thiếc hàn, vít hoặc mạng chia công suất.
- Mảng dọc X, hướng chính +Z, các vị trí cách nhau 48 mm. Reflector chung 100 × 100 mm cho đơn, 436 × 100 mm cho 1 × 8, dày 1 mm. Đây là giá trị khởi tạo. Với N phần tử bước d, cần chiều dài tối thiểu (N−1)d + rộng phần tử. Chừa thêm biên. Hai vách tùy chọn chạy dọc X. Chỉ dùng reflector này với mảng phẳng.
- Cổng lẻ P45, chẵn M45 theo hướng đặt balun danh định. Xác minh hướng phân cực thực bằng trường xa. Mỗi cổng nối từ reflector đến chân đường cấp. CST tạo 2 hoặc 16 cổng độc lập. Muốn tổng hợp búp, áp biên độ và pha từ ports.csv trong CST cho phân cực cần xét, đặt các cổng phân cực kia về biên độ 0 khi tổ hợp kết quả.
- CST dựng dải 3,2–5,2 GHz, monitor giữa ba dải tham khảo riêng của đơn hoặc mảng. Quét 3 dải dùng 9 điểm với trọng số cố định, không đổi khoảng cách vật lý. AF giả định phần tử đẳng hướng, bỏ qua ghép tương hỗ và ảnh hưởng balun. AF đơn phẳng nên không có HPBW và SLL. Chưa xác nhận cộng hưởng, gain hoặc độ cách ly bằng solver thật.
- Kiểm thử ngoại tuyến bằng python -m unittest tests.test_station183 -v . Cần thử thực tế trên CST 2024 trước khi dùng chế tạo.
