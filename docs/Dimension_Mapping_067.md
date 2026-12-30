# UAD 0.6.7 • Dimension Mapping

## Thử trên ba trang mẫu

1. Cài theo README.md. Chọn Nghiên cứu → Open PDF… → assets/demo/demo_dimensions.pdf. Chọn Extract PDF và mở tab Dimension Mapping.
2. Chọn P1 ở danh sách hình trong tab. Nhấp một dòng trong Paper references để hiện cạnh đang ghép bằng nét đỏ và xem đoạn dẫn. Open drawing mở hình gốc. Open reference mở trang chứa số đo. Hai trang có thể khác nhau.
3. Trong Estimated sizes, X là chiều ngang và Y là chiều dọc khung bao. Đây là kích thước ước tính. So sánh với số liệu gốc tại cột PDF mm. Khi xoay anten, W có thể là Y.
4. Chọn P2. UAD lấy bán kính trung bình theo hai trục ảnh. Trường Radius dùng nửa đường kính. Kiểm tra đường kính ước tính xấp xỉ 24 mm.
5. Chọn P3. Trạng thái Conflict giữ trống các kích thước quy đổi. Trong bài tập này Wg = 36 mm là mốc đúng. Chọn dòng Wg, kiểm tra vùng Ground và trục X, nhập 36 nếu cần, nhấn Apply scale. Kích thước Y ước tính xấp xỉ 24 mm, khác Lg = 12 mm đã cố ý ghi sai trong tài liệu mẫu. Reset to auto khôi phục kết quả tự động cho riêng hình này.
6. Chọn Export all… trước khi đóng tab để lưu kết quả hiện hành. Đóng tab sẽ xóa kết quả tạm. Mở lại PDF sẽ tính lại từ đầu.

| Trang | Mốc trong PDF mẫu | Tỷ lệ tham khảo |
|---|---|---|
| 1 | Wp 32, Lp 20, Wf 3, Lf 7 mm | Khoảng 17,35 px/mm |
| 2 | R 12, Wf 2 mm | Khoảng 19,07 px/mm |
| 3 | Wg và Lg mâu thuẫn | Chưa quy đổi tự động |

## Quy tắc ghép

| Ký hiệu | Vùng và cách đo |
|---|---|
| W, Wp, L, Lp | Bề rộng và chiều dài patch chữ nhật hoặc vuông |
| R, Rp, Dp, patch diameter | Bán kính hoặc đường kính patch tròn |
| Wf, Lf | Cạnh ngắn và dài của đường cấp đã nhận dạng |
| Wg, Lg | Ground. Không dùng kích thước Board thay cho Ground |
| Wb, Lb | Vùng Board |
| Slot width, Slot length | Cạnh ngắn và dài khi chỉ có một khe |
| Board size, Patch size, Ground size | Cặp số X × Y theo thứ tự ghi trong bài. Cần xác nhận hướng |
| Patch side | Trung bình hai cạnh patch vuông |

UAD đọc chữ và bảng có lớp văn bản, hỗ trợ mm, cm, µm, um, mil, mils và dấu phẩy thập phân. Có thể lấy đơn vị từ tiêu đề bảng, dòng giá trị hoặc khai báo đơn vị chung rõ ràng trong trang. Không OCR chữ in trong ảnh. Các ký hiệu khác chuẩn như Ws, Ls có thể chỉ nền hoặc khe nên cần đối chiếu thủ công.

Mỗi hình hiệu chuẩn riêng. Khi có nhiều hình nhận dạng được trên cùng trang, UAD chỉ tự ghép số đo có chỉ dẫn số hình rõ ràng. Số hình trong chú thích phải duy nhất để tự ghép từ trang khác. Nếu số đo nằm trên trang khác mà không chỉ rõ hình, chọn nó ở Reference hoặc nhập trực tiếp số mm, chọn ID và trục, nhấn Apply scale. Các lựa chọn này thay đổi tỷ lệ của hình đang xem, không sửa PDF hay các số đo đã trích xuất.

## Kiểm tra tỷ lệ

Tỷ lệ mỗi mốc bằng số pixel chia cho kích thước mm. UAD thử hai hướng W/L, ưu tiên chiều dài song song với đường cấp. Nếu thiếu hướng và hai cách đặt trục cùng khớp nhưng cho tỷ lệ khác nhau, cần xác nhận thủ công. Tỷ lệ chung là trung vị các mốc có độ dài ít nhất 24 px, hoặc tất cả nếu không có mốc dài. Mỗi trục của cùng vùng chỉ đóng góp một lần. Mốc ngắn vẫn được kiểm tra. Ngưỡng thực nghiệm cho sai lệch là 2 px cộng 4% chiều dài mốc trên ảnh. Error px bằng pixel quan sát trừ mm trong bài nhân với tỷ lệ đang dùng. Ngưỡng này dùng để phát hiện bất nhất, không phải dung sai chế tạo.

- Consistent có nhiều mốc phù hợp trong ngưỡng. Single reference chỉ có một mốc độc lập.
- No geometry hoặc No reference cho biết thiếu vùng hay thiếu số đo tương ứng.
- Ambiguous axis, Conflict và Not to scale không tự quy đổi. Với hình ghi không đúng tỷ lệ, không dùng một mốc để suy ra kích thước chế tạo.
- Manual dùng một mốc do người dùng chọn. Kiểm tra lại các sai lệch trước khi sử dụng. Hình phối cảnh, biến dạng không đều, nhiều lớp hoặc phần đường cấp bị che có thể làm kết quả sai.

## Tệp đầu ra

- dimensions.json lưu SHA-256, danh sách candidates và nguồn, links theo hình, ID vùng, trục, sai lệch, trạng thái, px_per_mm, mm_per_px, thông tin manual nếu có và các kích thước. box_mm lấy gốc trên trái ảnh cắt, X sang phải, Y xuống dưới. size_mm là kích thước khung bao theo X, Y.
- dimensions.csv dùng UTF-8 BOM, một dòng mỗi vùng, để mở trong Excel. Ô trống nghĩa là chưa tính được.
- extraction.json có cùng báo cáo trong trường dimensions. geometry.json vẫn giữ đơn vị ảnh gốc. Không dùng tọa độ point của trang PDF làm đơn vị cơ khí.

Tệp chỉ cung cấp kích thước và khung bao. Kiểm tra nguồn, trục và tỷ lệ trước khi dựng lại mô hình. Phiên bản này chưa tự chuyển các vùng ảnh thành hình học CST.

## PowerShell

Chạy trong thư mục có main.py. Chọn thư mục kết quả chưa tồn tại khi dùng dòng lệnh.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_dimension_mapping -v
.\.venv\Scripts\python.exe -m research.extract assets/demo/demo_dimensions.pdf exports/demo_067
Import-Csv exports/demo_067/dimensions.csv | Format-Table
```
