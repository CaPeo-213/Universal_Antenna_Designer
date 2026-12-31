# UAD 1.9.0 · Simulation Control Center

Giải nén vào thư mục riêng và làm theo mục **Cài mới trên Windows x64** ở [README](../../README.md). Giữ lại dự án và cấu hình riêng của bạn. Kiểm tra đường dẫn cài đặt và thư viện Python trong `config/cst_config.yaml`. Chạy `python main.py` bằng môi trường Python 3.9 x64 của UAD.

![RF Workbench cạnh Thiết kế](ribbon.png)

## Lần đầu chạy trực tiếp

1. Trong **Mô phỏng → Simulation Control Center**, nhấn **Tìm phiên**, chọn PID của CST 2024 rồi **Kết nối**. Nếu UAD đã kết nối, trung tâm dùng lại phiên đó. Muốn đổi phiên, ngắt kết nối ở thẻ CST trước. Chỉ chọn phiên mới khi cần mở CST.
2. Nhấn **Đồng bộ**, chọn đường dẫn và **Chọn dự án**. Kiểm tra dòng **Dự án đích** vì tab đang xem trong CST có thể khác. Hoặc **Mở .cst** trên bản sao. Thao tác chạy sẽ lưu cấu hình và kết quả vào chính dự án này.
3. Để thử từ đầu, dùng **Dựng từ JSON** với một mẫu bên dưới. Chọn tên .cst mới. Dựng mô hình và chạy solver là hai bước riêng. Chỉ dùng tệp đáng tin cậy.
4. **Đọc tham số / cổng** và **Kiểm tra trước khi chạy**. Xem History, port, excitation, vật liệu, tiếp xúc, biên, mesh và monitor trong CST. Giá trị null nghĩa là API không cung cấp dữ liệu. Số cổng VBA có thể chỉ phản ánh waveguide. Danh sách solver khả dụng nếu có chưa xác nhận quyền sử dụng license tại thời điểm chạy.
5. Lần đầu giữ cấu hình dự án hoặc nạp [keep.json](keep.json). Chỉ bật đổi dải khi dự án đang dùng GHz. Kiểm tra lại monitor nếu đổi tần số. Số luồng 0 giữ nguyên. Các lựa chọn Time Domain, Frequency Domain, Integral Equation, Eigenmode và Asymptotic gửi lệnh đổi solver. Không tự chuyển các điều kiện biên hay kích thích giữa các solver.
6. Nhấn **Chạy solver CST**, đọc tên dự án và danh sách thay đổi rồi xác nhận. Khi hỗ trợ kết nối lại cùng PID, giao diện dùng một luồng riêng gắn vào đúng dự án. **Yêu cầu dừng** cần API trạng thái và dừng solver. Có thể dùng Stop trực tiếp trong CST. Chế độ đồng bộ có thể khóa giao diện đến khi CST trả về. Tránh đổi hoặc đóng dự án lúc chạy.
7. Kiểm tra hội tụ và Messages trong CST. Mở **S-Parameters** hoặc chọn đơn vị gốc, trở kháng và Run ID trước khi mở **Mạng nhiều cổng**. Với kết quả bị khóa, đóng dự án sau khi lưu rồi mở file qua RF Workbench. Dữ liệu từng lượt trực tiếp nằm ở `projects/.uad_compute/control/<thời gian>/`. Xem request.json, run.json và messages.log. Trạng thái returned chỉ cho biết API đã trả về. Nếu lỗi giữa chừng, xem History vì một phần lệnh có thể đã được áp dụng.

![Điều khiển mô phỏng](center.png)

## Mẫu thử trong assets/demo

| Thiết kế | JSON | Số cổng dự kiến |
|---|---|---|
| Patch | demo.json | 1 |
| Trạm gốc ±45° | fit1871/1x1/array.json | 2 |
| Mảng 1×8 | fit1871/1x8/array.json | 16 |
| Mảng có mạng cấp | fit1871/feed/feed.json | 2 |
| LC thông thấp | rf187/lowpass/rf.json | 2 |
| Lọc Hairpin | microstrip152/Hairpin/microstrip.json | 2 |
| Wilkinson | divider185/50/divider.json | 3 |
| Coupler vòng | coupler186/ring/circuit.json | 4 |

Kiểm tra JSON dùng bộ dựng của từng công cụ, kiểm tra đánh số cổng, vật liệu và dải tần. Mạch LC kiểm tra pad, nối tắt nối tiếp và điểm xuống mass. Mảng dùng kiểm tra balun của bộ dựng khi mẫu hỗ trợ. Với dự án ngoài hoặc hình học đã chỉnh trong CST, vẫn cần kiểm tra va chạm và tiếp xúc trong CST. Với JSON chưa hỗ trợ, dựng trong công cụ gốc rồi chọn .cst đã lưu.

## GPU và hàng đợi

- [td_gpu.json](td_gpu.json) yêu cầu Time Domain, một GPU, tối thiểu 3 GiB VRAM trống và 2 GiB RAM trống. Đây là ngưỡng ví dụ. So sánh với thẻ Ước lượng mesh, chỉnh theo mô hình. Kiểm tra số ô nhập vì giá trị mặc định không đại diện cho mesh thực.
- Khi cho phép chuyển CPU, UAD có thể đổi trước khi chạy nếu bước xét GPU không đạt. Thiếu RAM dưới ngưỡng vẫn chặn chạy. UAD không tự chạy lại khi CST lỗi. Kiểm tra Hardware Acceleration và license trong CST. GPU positive/negative/unknown phản ánh dòng log mới mà UAD nhận diện. Nếu API không xuất Messages, dùng Đọc log GPU với log riêng của lượt chạy. Tải GPU tổng trên máy không xác định solver nào đang dùng GPU.
- Hàng đợi CST dùng tiến trình batch riêng cho dự án Time Domain đã lưu và đóng ở mọi phiên. Có thể xuất hiện cửa sổ CST hoặc thông báo Frontend License Released. Dùng thẻ Điều khiển để chạy trong phiên đang mở. Cấu hình trực tiếp không áp dụng tự động vào hàng đợi.
- Thêm các file riêng, đặt ưu tiên và bắt đầu. Các lượt cùng mức ưu tiên theo thứ tự danh sách. Tạm dừng cho phép lượt đang chạy kết thúc. Tiếp tục bằng nút chạy hàng đợi. Sau gián đoạn hãy kiểm tra PID, dự án và kết quả trước khi xác nhận lượt chưa rõ trạng thái. Không tự chạy lại lượt đó.
- Thẻ Tổng quan và Tiến trình CST theo dõi phần cứng khi hệ thống cung cấp dữ liệu. Benchmark / lịch sử lưu thời gian và hỗ trợ xuất dữ liệu. So sánh CPU và GPU trên hai bản sao cùng cấu hình, kiểm tra sai khác S trước khi so thời gian.

## Kiểm thử

Chạy `python -m unittest tests.test_control190 -v`. Kiểm thử ngoại tuyến dùng giao diện PySide6 và CST giả lập. Cần thử trên Windows với CST 2024 để xác nhận API gắn PID, lệnh VBA theo solver, dừng solver, license, phần cứng và kết quả EM. Ưu tiên kiểm tra patch và LC trước khi chạy mảng lớn.
