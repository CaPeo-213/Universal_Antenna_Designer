# UAD 1.5.0 · Automatic Parameter Sweep và RF Filter Designer

## Chạy trên Windows

Giải nén vào thư mục mới. Mở PowerShell tại nơi có main.py. Nếu dùng lại môi trường v1.4.0 Fixed đã kích hoạt, bỏ qua hai lệnh đầu. Giữ Pillow 11.3.0 cho Python 3.9.13 x64.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python -m unittest tests.test_v150 -v
python main.py
```

## Quét tham số anten

1. Nhấn Ctrl+L, chọn Rectangular Patch và bấm **Sweep…** cạnh Optimize in CST. Hoặc vào **Thiết kế → Quét tham số JSON…** và chọn assets/demo/v150/design.json. Muốn giữ kích thước đã chỉnh trong Designer, hãy dùng file thiết kế vừa lưu.
2. Đánh dấu patch_length_mm với đầu 18, cuối 19, bước 0,5. Chọn thêm patch_width_mm với đầu 23, cuối 25, bước 1. Bỏ chọn feed_width_mm. Kết quả là chín tổ hợp. Dùng đơn vị mm cho biến có đuôi _mm và số không thứ nguyên cho pattern_ratio. Giá trị cuối chỉ được lấy khi nằm đúng bước. Tối đa 256 tổ hợp mỗi đợt.
3. Chọn **Kiểm tra ngoại tuyến**. Xem trạng thái planned ở chín hàng. Nhấp đúp để mở thư mục của từng lượt. Đối chiếu với chín thư mục case_001 đến case_009 trong assets/demo/v150. Chế độ này dựng và kiểm tra dữ liệu hình học, cổng, lệnh và thiết lập mô phỏng. Nó không gọi solver, không đánh giá mesh thực và không tạo kết quả RF.
4. Trên máy có CST 2024, kiểm tra config/cst_config.yaml và thử Detect API. Nên thử một lượt với đầu bằng cuối trước. Đặt BW theo MHz đối xứng quanh f₀, trở kháng cổng, mục tiêu S11, VSWR và Gain. Feed x/R của patch tròn mặc định 0,35. GPU dùng luồng batch sẵn có và phụ thuộc giấy phép cùng cấu hình CST. Xem solver log để xác nhận.
5. Nhấn **Chạy CST** để khởi động tiến trình riêng. Mỗi tổ hợp hợp lệ tạo một project mới. Hai lần nhấn kiểm tra và chạy sẽ tạo hai thư mục độc lập. Không cần mở sẵn dự án. Giới hạn thời gian và nút dừng có hiệu lực giữa các lượt, không ngắt solver đang chạy. Thời gian bằng 0 nghĩa là không giới hạn.
6. Mở **Mẫu tốt nhất** sau khi quét. Nút chỉ khả dụng khi có đủ dữ liệu cho mục tiêu chọn. Mở best_design.json qua Sweep JSON để quét tinh với bước nhỏ hơn.

![Quét hai biến](sweep.png)

### Đọc báo cáo

Thư mục dự án chứa sweeps/plan_* hoặc sweeps/cst_*. seed.json giữ thiết kế gốc, job.json lưu cấu hình, sweep.csv lưu từng lượt, summary.json tổng kết. Mỗi case_* có result.json, design.json nếu hợp lệ và error.txt nếu lỗi. Lượt chạy CST thành công có antenna.cst và s11.csv. Xem worker.log hoặc error.json nếu tiến trình không khởi động được. Lỗi một tổ hợp được ghi nhận để tiếp tục tổ hợp sau.

- S11 max là giá trị xấu nhất trong dải, có nội suy độ lớn tại hai biên. VSWR max lấy cùng điểm. Gain là đỉnh tại f₀ của cổng 1. Hiệu suất bức xạ tính theo 100 × 10^((Gain_dBi − Directivity_dBi)/10) ở cùng monitor, không phải hiệu suất tổng. Nếu CST không xuất được một trong hai giá trị, xem ghi chú và kiểm tra gain.bas, directivity.bas hoặc tên monitor. Không suy hiệu suất từ S11.
- Chế độ sai lệch dùng giới hạn phản xạ nghiêm hơn giữa S11 và VSWR, kết hợp độ thiếu Gain bằng căn tổng bình phương theo dB. Điểm 0 là đạt đủ mục tiêu. Khi bằng điểm, ưu tiên S11 thấp hơn, sau đó Gain cao hơn. Ba chế độ còn lại xếp riêng theo S11, Gain hoặc hiệu suất. Tốt nhất chưa chắc đạt mọi chỉ tiêu. Không xếp hạng theo một đại lượng bị thiếu.
- Quét tham số hình học của phần tử đơn, gồm các mẫu gốc, mẫu phẳng Pro và Fractal Pro. Với mẫu phẳng cần xác nhận điểm cấp nếu chưa có. Hình có ràng buộc tùy chỉnh có thể không co giãn được. Mảng nhiều cổng và lưỡng cực chéo hai cổng không nằm trong luồng quét này. Tích hợp CST được thử bằng API mô phỏng, cần xác nhận trên máy thật.

## Thư viện lọc LC

Vào **Thiết kế → Bộ lọc RF…**. Chọn một dải, đổi loại lọc và xem bảng L (nH), C (pF), S21, S11 và sơ đồ. BP dùng cả hai biên. HP dùng biên dưới. LP dùng biên trên. Với HP và LP, ô không sử dụng bị khóa. Có thể nhập tần số tùy chỉnh. Hai dải cuối giữ nguyên phần giao nhau theo yêu cầu.

| Thư mục trong assets/demo/v150 | HP, MHz | LP, MHz | BP, MHz |
|---|---:|---:|---|
| 758-788 | 758 | 788 | 758–788 |
| 925-960 | 925 | 960 | 925–960 |
| 1805-1880 | 1805 | 1880 | 1805–1880 |
| 2110-2170 | 2110 | 2170 | 2110–2170 |
| 2300-2390 | 2300 | 2390 | 2300–2390 |
| 2400-2485 | 2400 | 2485 | 2400–2485 |
| 2500-2600 | 2500 | 2600 | 2500–2600 |
| 2600-2690 | 2600 | 2690 | 2600–2690 |
| 3600-3800 | 3600 | 3800 | 3600–3800 |
| 3800-3980 | 3800 | 3980 | 3800–3980 |
| 5150-5500 | 5150 | 5500 | 5150–5500 |
| 5490-5850 | 5490 | 5850 | 5490–5850 |

![Đáp tuyến thông dải](filter.png)
![Sơ đồ LC](circuit.png)

Mỗi thư mục có ba mẫu BP, LP, HP. Mở filter.json bằng **Mở filter.json…**. Mặc định dùng Butterworth bậc nguyên mẫu 3, hai đầu 50 Ω. Có thể chọn Butterworth 1–9 hoặc Chebyshev I bậc lẻ 1–9, ripple 0,01–3 dB. BP chuyển mỗi nhánh thành một cặp cộng hưởng, nên bậc truyền đạt bằng hai lần bậc nguyên mẫu. Với Butterworth lý tưởng, S21 tại biên khoảng −3,0103 dB. Chebyshev I dùng mức ripple làm biên.

Thử sửa L1, nhấn **Áp dụng giá trị đã sửa**, so sánh S21 và xuất trước khi đổi thông số. **Tổng hợp lại LC** thay bảng đã sửa bằng giá trị tính toán. **Xuất S2P / SPICE / BOM…** tạo thư mục mới với filter.json, filter.s2p (MHz, RI, S11 S21 S12 S22), response.csv, BOM.csv, filter.cir và ảnh. SPICE dùng nguồn AC 2 V với điện trở trong bằng tải, vì vậy mức điện áp ra tham chiếu 1 V tương ứng S21. File mẫu đã có dữ liệu và netlist, ảnh từng bộ lọc được tạo khi xuất từ giao diện.

Đây là mạch LC lý tưởng. Ví dụ BP 3600–3800 MHz có thể cho tụ dưới 0,05 pF, nên ký sinh PCB có thể làm thay đổi mạnh đáp tuyến. Cần kiểm tra khả năng mua, Q, tần số tự cộng hưởng và mô hình linh kiện, sau đó mô phỏng điện từ hoặc đo VNA. Các mẫu chưa phải layout PCB đã xác thực. Phần mềm xuất netlist, không tự gọi trình mô phỏng SPICE.
