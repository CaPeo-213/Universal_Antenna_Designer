# UAD 0.6.8 • Geometry Reconstruction

## Mở mô hình có sẵn

Chọn **Nghiên cứu → Mở mô hình dựng lại…** rồi mở **assets/demo/reconstructed_068/design.json**. Mô hình minh họa lấy từ trang 1 của demo_research.pdf, có 9 vùng khoét. Mẫu lưu sẵn đã bật ground kín ở mặt sau để minh họa. Khi tạo mới từ PDF, tùy chọn này mặc định tắt.

![Cửa sổ dựng hình với mô hình từ PDF](Reconstruction_068.png)

## Dựng từ bài báo

1. Chọn Nghiên cứu → Open PDF… → assets/demo/demo_dimensions.pdf. Nhấn Extract PDF rồi chuyển tới Dimension Mapping.
2. Chọn P1, so sánh Wp, Lp, Wf và Lf. Kiểm tra mặt nạ trong Geometry → Region mask. Vùng bị nhận dạng sai sẽ đi vào mô hình.
3. Nhấn Reconstruct 2D / 3D… Nếu chưa có tỷ lệ, kiểm tra lại hình, vùng và mốc chuẩn trước khi dùng Apply scale. Không dùng hình ghi rõ sai tỷ lệ.
4. Kiểm tra nguồn vật liệu và các ô có giá trị mặc định. Khi có một bản ghi điện môi phù hợp trên cùng trang, UAD gợi ý các giá trị đọc được. Tần số và độ dày kim loại được gợi ý khi chỉ có một giá trị tương ứng trên trang. Chọn hàng PDF khác sẽ thay nhóm thông số nền và để trống trường thiếu.
5. Nhập Extra margin nếu cần mở rộng nền đều bốn cạnh. Chỉ bật **Add full PEC ground on back** nếu thiết kế thực sự có mặt sau phủ kín. Nếu hình là Ground thì mẫu khoét nằm ở mặt dưới và tùy chọn này bị khóa.
6. Sau khi sửa, nhấn **Update preview**. Mở **2D pattern** để xem đường bao và **3D stack** để xoay bằng chuột. Mọi chỉnh sửa cần được cập nhật trước khi xuất.
7. Nhấn **Export model…** và chọn thư mục cha. UAD tạo thư mục mới, thêm hậu tố nếu trùng. Export all… ở tab trích xuất vẫn dành cho dữ liệu phân tích PDF.

## Dữ liệu và giả định

| Tệp | Cách sử dụng |
|---|---|
| design.json | Bản nháp UAD loại pdf_planar. Mở lại qua Nghiên cứu → Mở mô hình dựng lại… mà không cần PDF gốc. |
| model.obj | Hình học 3D gồm các khối hộp riêng. Chọn mm khi nhập vào phần mềm khác. |
| top_view.png hoặc bottom_view.png | Hình chiếu vùng kim loại theo hướng ảnh gốc, trục Y hướng lên. |
| stack_3d.png | Hình xem trước các lớp. |
| geometry.bas | Macro hình học VBA thử nghiệm. Chưa xác nhận trong CST 2024. |
| README.txt | Ghi chú kèm mô hình. |

Nguồn ảnh là mặt nạ phân vùng theo ID. UAD ghép các dải pixel liền nhau thành các hộp chữ nhật không chồng lấn. Các vùng Slot được để trống. Số lượng khe phụ thuộc bước nhận dạng. Giới hạn 4096 hộp trên mỗi mẫu. Đường cong có bậc thang theo độ phân giải, đây chưa phải bản vẽ CAD chính xác. Không suy ra via, balun, cổng, các lớp bị khuất hoặc hình học ngoài mặt phẳng.

Gốc tọa độ ở tâm nền theo X và Y, Z = 0 tại đáy điện môi. Khi không thấy Board, UAD dùng khung kim loại cộng lề 3 mm mỗi cạnh. Khi thấy Board, lề bổ sung bằng 0. Nền là hình chữ nhật. Tên vật liệu là nhãn. Khi thiếu dữ liệu, các giá trị khởi đầu là FR4, εr = 4,3, tanδ = 0,02, h = 1,6 mm, kim loại PEC dày 0,035 mm và tần số tham chiếu 3,8 GHz. Đây là thông số minh họa, cần đối chiếu lại với bài báo. Tần số tham chiếu dùng cho tổn hao điện môi, không tự tính lại kích thước đã hiệu chuẩn.

## CST Studio Suite 2024

Macro được xuất thành tệp để kiểm tra. Nút Export model… không chạy macro tự động. Từ bản 0.6.9, dùng [Generate in CST](PDF_to_CST_069.md) để gửi trực tiếp. Nếu thử, dùng dự án 3D trống, đặt đơn vị mm, kiểm tra mã và chạy một lần. Kiểm tra các khối PEC tiếp xúc, khe, mặt sau và vật liệu trước khi thiết lập port, biên, lưới và solver. Cần cân nhắc hợp nhất các khối cùng điện thế trong CST. Không mở loại JSON này bằng Patch Designer hoặc Simulation Setup. Không dùng trực tiếp để chế tạo khi chưa xác nhận kích thước.

## PowerShell

Sau khi cài theo README.md, có thể thử luồng không mở giao diện với hai thư mục đầu ra chưa tồn tại.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_reconstruction tests.test_reconstruction_ui -v
.\.venv\Scripts\python.exe -m research.extract assets/demo/demo_dimensions.pdf exports/paper_068
.\.venv\Scripts\python.exe -m research.reconstruction_export exports/paper_068 exports/model_068 --page 1 --figure 1 --substrate FR4 --epsilon-r 4.3 --tan-delta 0.02 --substrate-height-mm 1.6 --copper-thickness-mm 0.035 --frequency-ghz 3.8 --full-ground
```

Tham số --figure dùng thứ tự hình trên trang trong UAD. Bỏ --full-ground nếu không có căn cứ về mặt sau. Có thể dùng thư mục đã lưu bằng Export all… sau khi hiệu chuẩn thủ công.
