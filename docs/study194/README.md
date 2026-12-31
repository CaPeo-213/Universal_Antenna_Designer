# UAD 1.9.4 · Parametric Study Pro

Mở **Mô phỏng → Parametric Study Pro**. Công cụ quét cũ vẫn hoạt động độc lập. Xem [cài đặt Windows](../../README.md) và [kết nối CST 2024](../control190/README.md).

## Thử ngay với mẫu mạch LC

1. Nhấn **Mẫu LC → Xem tổ hợp**. Mẫu dùng mạch thông thấp trong assets/demo/rf187/lowpass/rf.json. L1 thay đổi 2,97–3,63 nH, C1 thay đổi 2,43–2,97 pF. L2 theo công thức L1. Grid tạo 25 tổ hợp.
2. Nhấn **Chạy nghiên cứu mới**. Chế độ RF dùng bộ tính mạch ladder của UAD trên CPU. Không cần CST. Mở **Đồ thị và độ nhạy**, chọn S21_dB và Heatmap. Đối chiếu [example.csv](example.csv).
3. Ở 2 GHz mẫu này có hệ số Spearman khoảng −0,926 với C1 và −0,410 với L1. Kết quả chỉ áp dụng trong miền đang khảo sát. Vì L2 đi theo L1, ảnh hưởng của L1 bao gồm cả biến đổi của L2.
4. Giữ nguyên cấu hình và chạy nghiên cứu mới với cache bật. Các lượt có thể hiện cached. Để kiểm tra dừng và tiếp tục trên máy nhanh, dùng Latin Hypercube, 200 mẫu, tắt cache. Bấm **Dừng sau lượt này**. Mở lại study.json, chọn **Tiếp tục bản đã lưu**.

![Quản lý biến](parameters.png)
![Độ nhạy](heatmap.png)

## Nguồn dữ liệu và CST

- **RF** tính mạng S của mô hình RF Circuit ladder. Giá trị linh kiện nằm trong design.rows.0.1, design.rows.1.1… Chỉ số bắt đầu từ 0. Cột cuối là chỉ mục trường trong hàng linh kiện, 1 là giá trị.
- **UAD JSON → CST** dựng một dự án mới cho mỗi lượt từ JSON được Simulation Control Center hỗ trợ. Ví dụ mở assets/demo/demo.json, bỏ khóa parameters_geometry_overrides_patch_length_mm, chọn Linear và đặt GHz đo là 3,8. Với patch, các kích thước tính được chuyển thành kích thước cố định để quét độc lập. Với mảng, thử assets/demo/fit1871/1x1/array.json, chọn source.gap. Chỉ chọn tham số thực sự được bộ dựng sử dụng. Việc đổi tần số thiết kế không tự thay đổi GHz đo. Một số hình học có ràng buộc riêng, bộ dựng sẽ kiểm tra khi tạo từng lượt.
- **Dự án CST** dùng **Simulation Control Center** chọn dự án có Parameter List. Lưu đầy đủ thay đổi trong CST trước khi đọc biến. Nhấn **Đọc biến CST**. Chỉ các giá trị số đọc được được đưa vào bảng. Nếu API không trả về biến, có thể thêm tên đích thủ công, đúng tên trong CST. Tham số phụ thuộc có biểu thức trong mô hình nên để CST quản lý. Nếu gán trực tiếp giá trị số, biểu thức gốc của biến đó có thể bị thay thế. Cột đơn vị là nhãn, hãy dùng đúng đơn vị của mô hình.
- **Bỏ dòng** chỉ loại khỏi bảng. **Ghi giá trị vào CST** và **Xóa biến CST** tác động trực tiếp lên dự án mở sau khi xác nhận. Chọn các dòng số đã bỏ khóa. Kiểm tra Rebuild trong CST, lưu và đọc lại. Thao tác quét thông thường dùng bản sao, không phải hai nút sửa trực tiếp.
- Với CST, UAD mở phiên riêng, chạy tuần tự trong tiến trình nền. Bản sao lấy từ file .cst đã lưu, không tự đóng gói thư viện, liên kết ngoài, kết quả cũ hoặc thư mục kèm theo. Thử thiết kế tự chứa, 2–3 lượt trước. Đảm bảo giấy phép, dung lượng, mesh, cổng và solver phù hợp. Chỉ bật GPU cho HF Time Domain, lệnh yêu cầu 1 GPU. Xác minh trong log thực. Nếu mất điện hoặc worker lỗi, kiểm tra CST còn chạy hay không trước khi tiếp tục.

## Tham số và cách lấy mẫu

Tên biến dùng chữ Latin, số và dấu gạch dưới, không bắt đầu bằng số. Đích là tên CST hoặc đường dẫn JSON. Khóa giữ giá trị Gốc. Bỏ khóa, để công thức trống để quét độc lập. Công thức dùng tên biến UAD, ví dụ L2 đặt L1 hoặc W2 đặt 2*W1+gap. Hỗ trợ +, −, *, /, ngoặc, abs, sqrt, min, max. Ràng buộc mỗi dòng là một phép so sánh, ví dụ W1 > 2*gap. Dùng dấu chấm thập phân. Tổ hợp không thỏa bị đánh dấu blocked. Tham chiếu vòng, biến thiếu hoặc công thức sai phải sửa trước khi chạy.

| Phương pháp | Cách tạo tổ hợp |
|---|---|
| Linear | Một biến, từ Min đến Max theo Step, không vượt Max |
| Log | Một biến dương, số mẫu phân bố đều trên thang log |
| Custom | Một biến, danh sách giá trị cách nhau bằng dấu phẩy, chấm phẩy hoặc khoảng trắng |
| Grid | Tích Descartes các mức theo Step hoặc danh sách Custom |
| Random | Lấy mẫu đều độc lập theo Min, Max và Seed |
| Latin Hypercube | Mỗi biến có một điểm trong từng khoảng phân tầng |
| DOE | Toàn phần hai mức, thêm điểm tâm |
| OFAT | Một lượt gốc rồi đổi từng biến, giữ các biến còn lại tại gốc |

Tối đa 5.000 tổ hợp mỗi nghiên cứu. Bảng xem trước hiển thị tối đa 500. **Lưu nghiên cứu** tạo thư mục mới với study.json, nguồn, points.json và points.csv. Giữ nguyên cả thư mục. Tiếp tục luôn dùng các điểm đã lưu, kể cả với phương pháp ngẫu nhiên. Sau khi sửa cấu hình hãy tạo nghiên cứu mới.

## Đọc kết quả

- S11_dB và S21_dB lấy từ nội suy phần thực, ảo tại GHz đo. Chọn đúng đơn vị trục của dữ liệu CST. S11min_dB là cực tiểu trên các mẫu. f0_GHz là tần số ứng với cực tiểu trong dải. BW_MHz là băng S11 ≤ −10 dB bao quanh cực tiểu với hai biên xác định. Không dùng BW này làm băng thông truyền qua của bộ lọc. Thiếu dữ liệu hiển thị —.
- **Đọc Gain / η từ CST** thử đọc monitor farfield tại GHz đo, cổng [1]. Hiệu suất bức xạ suy từ tỉ số Gain/Directivity. Kiểm tra tên monitor trong CST. Để có HPBW chọn dòng kết quả → **Thêm FFS cho lượt chọn**, dùng FFS 3.0 đúng tần số, cổng và hệ trục. Thao tác cập nhật Gain, HPBW AZ co-pol và hiệu suất của riêng dòng này trong báo cáo. Không ghi ngược vào cache. Chọn phân cực và φ AZ trước khi lưu cấu hình. Xem [quy ước trường](../field193/README.md).
- Chọn nhiều dòng để chồng tối đa 20 đường S11 hoặc S21. Nếu chỉ chọn một dòng thì hiển thị tối đa 20 lượt đầu. Heatmap và Surface lấy trung bình tại cặp X/Y trùng nhau. Surface nối tam giác giữa điểm đo. Không coi vùng nội suy là kết quả mô phỏng. Scatter, Pearson và xếp hạng Spearman chỉ xét các cấu hình duy nhất có dữ liệu. Hệ số dốc là hồi quy từng biến, không khử ảnh hưởng của các biến khác. Tối thiểu ba cấu hình và có biến thiên mới xếp hạng. Tương tác và đáp ứng phi tuyến không đơn điệu có thể bị bỏ sót.

## Cache và phục hồi

Theo mặc định kết quả nằm trong projects/studies194. Lượt mới tạo thư mục riêng, lưu trace CSV, thời gian và result_NNNN.json. Tiếp tục bỏ qua ca hoàn tất có trace hợp lệ, thử lại ca lỗi và xử lý phần còn thiếu. Cache chia sẻ giữa các nghiên cứu cùng thư mục cha. Khóa dùng nội dung nguồn, giá trị đích, backend và cấu hình đo, gồm tag phiên bản solver / mesh / vật liệu. **Cập nhật tag** nếu đổi service pack, mesh hoặc vật liệu ngoài file. UAD không tự phát hiện thay đổi bên ngoài. Cache chỉ chứa dữ liệu số, không tái tạo file .cst. Nếu cần một mô hình mới cho mọi lượt hãy tắt cache.

Hạn mức áp dụng cho cache kết quả, không giới hạn dung lượng các dự án CST. Dọn mục cũ nhất sau khi chạy hoặc bằng nút dọn. Không sửa tệp study.json hay points.json để tiếp tục một nghiên cứu khác.

Kiểm thử bằng `python -m unittest tests.test_study194 -v`. Các thử nghiệm CST dùng đối tượng giả lập. Chưa xác nhận lệnh VBA, phiên CST 2024, GPU hoặc kết quả EM trên máy thật.
