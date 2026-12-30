# UAD 0.7.4 • Tối ưu toàn bộ Antenna Library và mô hình PDF

## Mở bộ tối ưu

- **Thiết kế → Thư viện anten → chọn mẫu → Optimize in CST…** mở trực tiếp mẫu mặc định với tùy chọn vật liệu dự án.
- **Open Designer… → Optimize in CST…** dùng thông số vừa sửa. Chỉnh f₀, kích thước hoặc bậc fractal tại Designer trước khi tối ưu.
- **Optimize design JSON / PDF…** đọc design.json hoặc best_design.json đã lưu. Nếu có bài báo PDF thô, dùng Research để nhận dạng, hiệu chuẩn và tái tạo hình học trước.
- **Nghiên cứu → Mở mô hình dựng lại… → Update preview → Optimize in CST…** dùng mô hình đang xem. Nút Generate in CST tiếp tục chỉ dựng hình học.

Màn hình Auto Design vẫn tự gợi ý năm họ cơ bản. Vào Antenna Library để chọn trực tiếp tất cả mẫu cho tối ưu.

## Chọn biến và mục tiêu

![Tối ưu Sierpinski Carpet](Fractal_074.png)

Bỏ đánh dấu biến muốn giữ cố định. Cần chọn ít nhất một biến. Bước và biên tìm kiếm tính theo phần trăm giá trị gốc. Biến bằng 0 phải được đặt giá trị dương từ Designer trước khi có thể tối ưu. Các bậc fractal, số director, loại vật liệu và số cổng được giữ cố định trong từng phiên.

| Nhóm | Số mẫu | Biến |
|---|---:|---|
| Patch chữ nhật, tròn | 2 | Dài, rộng, rộng đường cấp hoặc bán kính |
| Dipole, Wire Dipole, Cylindrical Dipole | 3 | Chiều dài mỗi nhánh, bán kính |
| Monopole, Wire Monopole, Cylindrical Monopole | 3 | Chiều dài thanh, bán kính |
| Yagi-Uda | 1 | Dài driven, director, reflector và hai khoảng cách |
| Minkowski Dipole, Hilbert Dipole | 2 | Bước hình học, rộng dải dẫn, khe cấp |
| Cross-Slot Patch I và II | 2 | Cạnh patch, khe, cấp nguồn, các khe con và bậc trong của mẫu II |
| Sierpinski Carpet, Vicsek Plus, Vicsek X, Cantor, H-Tree, Edge Minkowski | 6 | Cạnh patch, đường cấp, khe và tỷ lệ họa tiết |
| Mô hình tái tạo từ PDF | Riêng | Kích thước toàn vùng cắt theo X, Y |

Tần số trung tâm lấy từ thiết kế. Đặt BW, gain tối thiểu, ngưỡng S11 âm và VSWR tối đa. Kiểm tra dải quét, cổng, mesh, GPU và số lượt. Khi mở từ thư viện, mức khởi tạo là BW nhỏ hơn hoặc bằng 100 MHz và 10% f₀, gain 5 dBi, S11 −15 dB và VSWR 2. Đây là giá trị ví dụ, cần sửa theo anten. Chọn ít nhất 3 lượt để thử một biến theo hai chiều nếu chưa đạt mục tiêu. Lượt đầu dùng thiết kế gốc.

## Chọn cổng cho mô hình PDF

![Xác nhận điểm cấp PDF](PDF_port_074.png)

Thử **Antenna Library → Optimize design JSON / PDF… → assets/demo/pdf_feed_074.json**. Đây là mô hình minh họa có đánh dấu đầu đường cấp, chưa chạy solver.

1. Với lớp kim loại phía trên và mặt đất đầy đủ phía dưới, chọn một điểm trên kim loại ở vị trí cấp điện. Cổng rời nối theo Z qua đế. Chỉ bật Add full metal ground nếu đúng cấu trúc thực.
2. Với thiết kế cấp qua khe, chọn hai vùng dẫn tách rời theo X hoặc Y. UAD dò hai mép khe từ lần nhấp đầu, từ chối điểm ngoài kim loại, hai điểm cùng vùng hoặc đường bị một vùng khác chắn. Kiểm tra đoạn đỏ P1–P2, nhấn Chọn lại nếu cần. Khi phóng to xong, tắt Zoom trước khi nhấp điểm.
3. Nhấn **Xác nhận cổng và mở tối ưu**. Hai biến X/Y co giãn toàn bộ vùng cắt và lớp kim loại cùng các khe, giữ lề bổ sung và độ dày. Tọa độ cổng được tính lại trên lưới pixel gốc. Tối ưu độc lập X/Y có thể làm hình tròn thành elip. Chưa tối ưu riêng từng khe hoặc tái tạo lớp ẩn, cáp, via và balun.
4. Nếu chỉ có một vùng dẫn, không có ground và không có hai đầu cấp hợp lệ, cần bổ sung đúng hình học trước khi chạy. Phiên bản này hỗ trợ một cổng rời. Không tự đoán vị trí cấp hoặc thêm ground.

## Kiểm tra kết quả

- Chạy thử một lượt trên CST 2024 trước khi đặt nhiều lượt. Đối chiếu hình học, cổng, lưới và gain tại f₀. S11 và VSWR dùng mẫu xấu nhất trên dải, gain dùng giá trị đỉnh tại f₀. Xem [quy tắc chấm điểm](Optimization_071.md), [giới hạn mesh](Mesh_072.md) và [cấu hình chung](Sync_073.md).
- Trong thư mục dự án, mở optimization/opt_… để xem history.csv, job.json, best_design.json, best.json và summary.json. Mỗi run_… có dự án và dữ liệu riêng. Mở lại best_design.json trong Simulation Setup để kiểm tra với lưới mịn hơn. Đặt lại dải theo job.json. Mô hình PDF đã xác nhận lưu cả feed_px trong JSON.
- Bộ tìm kiếm cục bộ dừng khi đạt mục tiêu, hết lượt, hết thời gian, có yêu cầu dừng hoặc hết bước cải thiện. Không bảo đảm tìm được cực trị toàn cục. Kiểm thử tự động dùng API giả lập, không đo hiệu năng CST hoặc GPU thật.

Chạy kiểm thử tại thư mục chứa main.py sau bước cài đặt trong README.md.

```powershell
python -m unittest tests.test_library_opt -v
python -m unittest discover -s tests -v
```
