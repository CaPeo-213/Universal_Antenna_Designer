# UAD 1.5.3 • Tối ưu bộ lọc trên CST

![Bảng mục tiêu trước mô phỏng](optimizer.png)

## Cài đặt và chạy

Giải nén vào thư mục mới. Có thể dùng môi trường Python của 1.5.2. Nếu cài mới, tại thư mục có main.py mở PowerShell rồi chạy

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_filter_tune153 tests.test_microstrip152 -v
.\.venv\Scripts\python.exe main.py
```

Kiểm thử tự động dùng dữ liệu tổng hợp và đối tượng giả lập. Tối ưu thật yêu cầu Windows, CST Studio Suite 2024 có giấy phép solver, Python API tương thích với trình thông dịch và đủ dung lượng lưu tất cả dự án. Kiểm tra cst_install_dir và python_api_paths trong config/cst_config.yaml. Đường dẫn thứ hai trỏ tới thư mục chứa gói Python cst của bản CST đang dùng. Không cần mở sẵn dự án. Tiến trình riêng tạo DesignEnvironment và từng dự án mới. Không dùng dự án đang thao tác ở cửa sổ chính.

## Lần đầu trên máy có CST

1. Mở **Thiết kế → Bộ lọc RF…**, chọn BP, Butterworth, bậc 3, 2400–2485 MHz, 50 Ω. Tính lại và mở **Microstrip…**. Chọn Hairpin hoặc mở assets/demo/microstrip152/Hairpin/microstrip.json.
2. Kiểm tra PCB 2D và 3D. Bấm **Tối ưu CST • S11 / S21…**. Mặc định yêu cầu S11 ≤ −15 dB, S21 ≥ −2 dB trên toàn dải thông. Có thể bật hai dải chặn riêng, ví dụ 2200–2300 và 2600–2700 MHz, S21 ≤ −20 dB. Các giá trị này là mục tiêu thử nghiệm.
3. Chọn **Lượt tối đa = 1** rồi **Chạy tối ưu CST**. Chọn thư mục ngắn như D:\RF. Đợi solver kết thúc. Dùng **Mở thư mục** để xem run_001/filter.cst. Kiểm tra 2 discrete port, đơn vị GHz, cấu trúc kim loại, khe cấp, độ mịn lưới và 1D Kết quả → S-Parameters → S1,1 cùng S2,1. Đối chiếu với S11.csv và S21.csv theo MHz. Đóng dự án sau khi kiểm tra. Nếu hết lượt, chưa đạt chỉ tiêu là bình thường.
4. Đặt 15–25 lượt hoặc ngân sách khác. Mỗi lần bấm chạy tạo thư mục mới và mô phỏng lại mẫu đầu. Có thể thay đổi cận từng biến. Chọn **Dừng sau lượt này** để ghi nốt kết quả. Không đóng CST hoặc xóa file khi solver đang chạy.
5. Kiểm tra bảng. Điểm nhỏ nhất tốt nhất, điểm 0 là đạt mọi ngưỡng trên dữ liệu đã lấy mẫu. Nét đứt là lần đầu, nét liền là tốt nhất. **Áp dụng tốt nhất** nạp lại thông số hình học vào Microstrip. Nút này cũng cho phép xem phương án chưa đạt, hãy đọc trạng thái. Thao tác không sửa file thiết kế gốc. Xuất PCB từ cửa sổ Microstrip để tạo gói thiết kế riêng.

## Thuật toán và biến

- Tìm kiếm theo từng trục trong khoảng Min–Max. Chạy mẫu gốc trước, thử hai phía quanh nghiệm tốt nhất của vòng với bước đầu bằng 1/4 khoảng. Nếu không cải thiện, chia đôi bước. Bỏ qua tổ hợp trùng, hình học không hợp lệ hoặc vi phạm giới hạn gia công đã kiểm tra. Dừng khi đạt đích, hết lượt, bước quá nhỏ hoặc người dùng yêu cầu. Đây là tìm kiếm cục bộ, không đảm bảo tối ưu toàn cục.
- **Hệ số dài** thay đổi chiều dài điện của các phần tử theo cách dựng từng mẫu. **Khe giữa** dùng chung cho các cặp cộng hưởng. **Khe cấp** dùng chung cho ghép đầu vào và đầu ra. Trong Microstrip, 0 nghĩa là bám theo khe giữa để tương thích JSON cũ. Khi tối ưu, giá trị thực được tách riêng và giữ cố định nếu bỏ chọn. Hairpin có thêm khe trong U. Trở kháng đường thay đổi chiều rộng và chiều dài tính lại. Hai cấu trúc LP dùng Z cao và Z thấp. Mạch stub và LP không có khe ghép cộng hưởng. Thay đổi hình học có thể làm thay đổi kích thước toàn bo.
- Chọn dải thông theo mục tiêu thực. Với LP mặc định dùng 15–80% tần số cắt, Short Stub dùng 96–104% tần số tham chiếu, Open Stub Notch dùng vùng bên dưới điểm chặn và một dải chặn quanh điểm đó. Công cụ hỗ trợ một dải thông và tối đa hai dải chặn. Không có chỉ tiêu pha hay group delay.
- Đọc biên độ phức S11, S21 từ kết quả CST, tính 20 log10 của mô đun, nội suy dB ở hai biên và xét các mẫu bên trong. Sai số là phần dương của S11 lớn nhất trừ ngưỡng S11, ngưỡng S21 trừ S21 nhỏ nhất, và S21 lớn nhất từng dải chặn trừ ngưỡng tương ứng. Điểm bằng tổng bình phương từng sai số nhân trọng số. Tăng trọng số S21 thông khi muốn ưu tiên giảm suy hao. Các dải chặn dùng chung trọng số.
- Mỗi lần tạo mô hình mới bằng VBA History và chạy HF Time Domain qua Python API. Khoảng mô phỏng từ 95% mép thấp nhất đến 105% mép cao nhất. Không thay thế dữ liệu CST bằng đường truyền lý tưởng. Kiểm tra lại thiết kế cuối với lưới tinh hơn, mật độ mẫu cao và stackup thực trước khi chế tạo. Chưa tính đầu nối, solder mask và dung sai sản xuất. Via là trụ đồng đặc.

## Hồ sơ kết quả

| Tệp hoặc thư mục | Nội dung |
|---|---|
| seed và job.json | PCB gốc, ngưỡng, trọng số, giới hạn, ngân sách |
| history.csv | Biến và cực trị từng lượt trên các dải yêu cầu |
| best.json | Trường folder cho biết thư mục tốt nhất, passed cho biết đã đạt hay chưa |
| run_001, run_002… | filter.cst và dữ liệu đi kèm, microstrip.bas, microstrip.json, DXF, S11.csv, S21.csv, score.json |
| status.json | Lý do kết thúc bình thường |
| skipped.log | Tổ hợp không hợp lệ nếu có |
| worker.log và error.json | Chẩn đoán lỗi khi kết nối, dựng hình, chạy solver hoặc đọc dữ liệu |

Có thể mở lại run_NNN/microstrip.json bằng nút mở trong Microstrip. Giữ thư mục kết quả CST đi kèm file .cst. Các tệp line_estimate nếu có là ước lượng v1.5.2 riêng, không dùng để chấm điểm. Nếu thiếu S2,1 hãy kiểm tra kích thích cổng số 1 và cây kết quả. Nếu thiếu điểm trong dải hãy kiểm tra đơn vị GHz, mật độ lấy mẫu và phạm vi quét. Mỗi dải cần ít nhất ba điểm nội bộ trên đường đang chấm. Khi lỗi, vòng tối ưu dừng và giữ kết quả các lượt đã hoàn tất. Không có tự khôi phục khi solver bị treo. Máy chạy kiểm thử phát triển chưa cài CST 2024, cần xác minh kết nối và dự án đầu tiên trên máy thật.
