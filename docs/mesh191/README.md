# Advanced Mesh Designer · UAD 1.9.1

Mở **Mô phỏng → Advanced Mesh Designer** hoặc mở từ **Simulation Control Center → Điều khiển**. Xem [cài đặt Windows](../../README.md) và [kết nối CST](../control190/README.md).

![Dự báo và thiết lập lưới](mesh.png)

## Thử nhanh không cần CST

1. Chọn **Nạp cấu hình** rồi mở `docs/mesh191/balanced.json`. Mẫu bật cả năm chỉ tiêu. Mặc định khi chưa nạp mẫu, chỉ ΔS được chọn.
2. Vào **03 Hội tụ**, dùng **Thêm CST / Touchstone / CSV** ba lần theo thứ tự `demo_1.csv`, `demo_2.csv`, `demo_3.csv` trong cùng thư mục. Đây là dữ liệu tổng hợp để kiểm tra thuật toán.
3. Mức 2 chưa đạt. Mức 3 đạt so với mức 2 với ΔS khoảng 0,01384, Δf₀ bằng 2 MHz, ΔBW bằng 0 MHz, ΔGain bằng 0,03 dB và Δη bằng 0,3 điểm phần trăm. Giảm ngưỡng ΔS xuống 0,01 và bấm **So sánh** để kiểm tra lại. **Xuất JSON** lưu tổng hợp và ngưỡng.

## Thiết lập cho anten hoặc mạch RF

1. Dùng **Simulation Control Center** để kết nối và dựng một dự án thử riêng như `assets/demo/demo.json` hoặc `assets/demo/microstrip152/Hairpin/microstrip.json`. Lưu dự án. Advanced Mesh Designer sử dụng dự án đích hiện tại. **Đọc thiết kế JSON** chỉ nhập thông tin thiết kế, không mở hoặc thay mô hình đích.
2. Chọn Hex hoặc Tet theo mesh và solver trong CST. Kiểm tra Fmax và εr. Nhập kích thước miền tính bao gồm khoảng không. **Đọc RAM / VRAM** lấy 80% dung lượng trống làm ví dụ ngân sách. Nếu dùng GPU trong CST, bật tính ngân sách GPU. Chế độ này chỉ tính bộ nhớ, không thay đổi thiết bị giải.
3. Chọn cấu hình và bấm **Dự báo**. Chọn **Áp dụng và đo lưới** để thay đổi History và đo mức đầu mà chưa chạy solver. Điền số ô đo vào trường tham chiếu để hiệu chỉnh. Đặt về 0 khi đổi mô hình, mật độ đầu, loại lưới hoặc vùng tinh chỉnh.
4. Với mảng ±45°, thử `assets/demo/fit1871/1x8/array.json`. Thẻ **02** tìm chi tiết theo tên tham số của thiết kế UAD, ví dụ clearance, kerf, khe cấp, via, bề dày PCB. Bước đề xuất bằng kích thước chia cho số ô trên chi tiết, có giới hạn Max. Kiểm tra tên khối sau các phép cắt và gộp. **Gợi ý khối** chỉ lọc theo tên, cần loại bỏ khối không liên quan. Có thể tự nhập component:solid. Không tự suy diễn tiếp xúc hoặc phân tích hình học 3D bất kỳ.
5. Muốn áp dụng cục bộ, trong CST đặt thử bước lưới trên một khối, sao chép đúng đoạn lệnh tương ứng trong History, thay toàn bộ tên khối bằng `{solid}` và bước mm bằng `{step}`, giữ nguyên dấu nháy của VBA. Dán vào thẻ 02. Chỉ dùng lệnh do bạn kiểm tra vì CST sẽ thực thi trực tiếp. Xem trước thẻ 04. Mẫu lệnh không lưu vào cấu hình. Nếu chưa có mẫu, bỏ các vùng đã chọn để chỉ áp dụng toàn cục.
6. Kiểm tra đơn vị, kích thích và solver. Chọn tiêu chí ở thẻ 03, bật **Tự tăng mức đến khi đạt** nếu muốn bỏ xác nhận giữa các lượt. Chọn **Chạy hội tụ CST**. UAD tăng mật độ toàn cục qua nhiều lượt với cùng thiết lập cục bộ. Đây là vòng lặp do UAD điều khiển. Adaptive Mesh Refinement nội bộ của CST vẫn theo cấu hình dự án. Giữ các thiết lập khác nhất quán để so sánh.
7. UAD kiểm tra dự toán trước khi cập nhật, sau đó kiểm tra số ô CST trả về trước solver. Quá giới hạn, số ô không tăng hay API lỗi sẽ dừng quy trình. **Việc tạo lưới có thể đã tiêu thụ bộ nhớ trước khi đo.** Từng lượt ghi kết quả vào cùng dự án và lưu CSV riêng trong `projects/.uad_compute/mesh191/<thời gian>/`. Lưu ý chạy đồng bộ có thể làm cửa sổ UAD tạm ngừng phản hồi. Dùng Stop trong CST nếu cần. Kiểm tra kết quả, trạng thái hội tụ solver và History sau mỗi lần thử đầu tiên.

| Cấu hình | Ô/λ yêu cầu | Lượt tối đa | Ô trên chi tiết |
|---|---:|---:|---:|
| Preview | 8 | 1 | 2 |
| Fast | 12 | 2 | 2 |
| Balanced | 20 | 3 | 3 |
| Accurate | 28 | 4 | 4 |
| Verification | 40 | 5 | 5 |
| Custom | 6–100 | 1–12 | 1–20 |

## Cách đọc kết quả và giới hạn

- Bước dự báo bằng 299,792458 / (Fmax GHz × √εr × mật độ). Max tăng mật độ theo bước sóng chân không nếu cần. Min dùng để chặn yêu cầu quá nhỏ. Đây là ràng buộc lập kế hoạch, không bảo đảm kích thước mọi ô của CST. Mật độ tăng theo hệ số, làm tròn lên và dừng tại 100. Preview chỉ dành cho dự báo hoặc đo.
- Dự toán dùng lưới đều trên miền hộp, hệ số 6 cho Tet, hoặc quy đổi từ số ô tham chiếu theo lập phương tỷ lệ mật độ. RAM dùng 0,5 GiB cộng 256 hoặc 768 byte/ô cho Hex hoặc Tet. VRAM dùng 0,5 GiB cộng 192 byte/ô. Thời gian dùng giây trên một triệu ô nhân với số triệu ô mũ 4/3 hoặc 1,5. Hiệu chỉnh bằng ca thực cùng solver và phần cứng. Đây là kịch bản ước lượng, không phải công thức của CST. Vùng cục bộ và thuật toán solver có thể thay đổi đáng kể con số thực.
- So sánh các lượt từ thưa đến mịn có cùng cổng, dải và trở kháng. ΔS là max trị tuyệt đối của hiệu S phức trên các trace, nội suy tuyến tính trên hợp hai trục tần số. Touchstone cần 50 Ω. Chọn đúng đơn vị gốc cho .cst. Dữ liệu CSV theo đúng định dạng mẫu, một cặp cột phần thực và ảo cho mỗi trace.
- f₀ là mẫu cực tiểu S11 trong dải, BW là băng S11 ≤ −10 dB chứa f₀ với hai biên nội suy. Cực tiểu ở biên hoặc thiếu giao điểm sẽ không đủ dữ liệu. Với lọc RF, BW này là băng phối hợp, không phải băng thông S21. Có thể chỉ chọn ΔS. Gain và hiệu suất nhập tay hoặc từ CSV, cần cùng tần số, định nghĩa và hướng. Không tự trích xuất farfield ở bản này.
- Mức đầu tiên đạt tất cả tiêu chí đã bật so với mức liền trước là gợi ý. Nên xác minh thêm một mức mịn hơn khi cần độ tin cậy cao. Kiểm tra bằng `python -m unittest tests.test_mesh191 -v`. Các thử nghiệm tự động dùng CST giả lập. Đặc biệt cần kiểm chứng khóa Tet, Mesh.Update, bộ đếm ô và đọc kết quả trên bản CST 2024 của máy.
