# UAD v0.5.1 • Fractal Patch

## Cập nhật từ v0.5.0

Đóng UAD, sao lưu source. Giải nén vào thư mục tạm, gộp nội dung UAD_v0.5.1_Update vào thư mục chứa main.py. Thay các tệp trùng tên. Nếu đã tùy chỉnh config/app_config.yaml thì chỉ sửa trường version thành "0.5.1". Giữ .venv, dữ liệu vật liệu và project cũ.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m unittest tests.test_slot_patch -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Thiết kế

Ctrl+L → Fractal Patch → Cross-Slot Patch I hoặc II → Open Designer. Hoặc mở assets/demo/demo_slot_patch_1.json và demo_slot_patch_2.json trong Designer này. Chuyển Template sẽ nạp mặc định, vì vậy hãy lưu bản đang sửa trước. Cuộn khung trái để chỉnh các thông số phía dưới.

![Mẫu I và vị trí cổng](Slot_I.png)

![Mẫu II trong không gian](Slot_II.png)

Đây là hai mô hình dựng gần đúng theo ảnh. Kích thước tính bằng mm. Bo 125 × 100, patch vuông cạnh 84, tâm tại gốc XY. Ground phủ toàn bộ mặt dưới. Chiều dày FR4 mặc định 1,6, εr 4,3 và tan δ 0,02. Lớp đồng mỗi mặt dày 0,035. Chọn vật liệu từ Material Manager hoặc chọn Custom để nhập εr và tan δ. File JSON giữ giá trị tại thời điểm lưu.

| Thông số | I | II |
|---|---:|---:|
| Bề rộng đường cấp nguồn | 3 | 3 |
| Rộng rãnh chính | 8 | 6 |
| Sâu rãnh chính từ mỗi cạnh | 28 | 28 |
| Khe hở mỗi bên đường cấp nguồn | 2,5 | 1,5 |
| Rộng × sâu rãnh con | Không dùng | 6 × 13 |
| Rộng × sâu bậc trong | Không dùng | 3 × 9 |

Feed nối từ mép trái của bo đến cuối rãnh trái. Chiều dài hiển thị bằng (Board X − Patch side)/2 + Inset depth. Thay đổi Inset depth ảnh hưởng cả bốn rãnh chính. Mẫu II có 16 rãnh con và ba bậc hẹp hướng vào tâm. Đặt Inner step depth bằng 0 để bỏ ba bậc. Không có bậc hẹp phía feed. Kích thước nhập tay, thay Target chỉ điều chỉnh tần số tham chiếu và dải mô phỏng. Chưa mô hình hóa đầu SMA.

## Kiểm tra trên CST 2024

- Chỉ dựng hình bằng Connect CST → New Project → mở Designer → Generate Geometry in CST. Dùng project trống. Trong UAD_Slot dự kiến có Ground, Substrate và Patch. VBA trừ rãnh bằng Solid.Subtract rồi gộp Inset_Feed vào Patch bằng Solid.Add. Đường feed có phần chồng nhỏ nằm hoàn toàn bên trong kim loại patch tại mối nối. Không tạo port ở bước này.
- Để mô phỏng, dùng Save Design JSON, đóng Designer, kết nối CST rồi chọn Thiết kế → Thiết lập mô phỏng → Open Design JSON. Tạo project mới, không cần dựng hình trước. Chấm đỏ ở mép trái là vị trí port dự kiến. Với mặc định, kiểm tra Port 1 từ ground (−62,5; 0; 0) tới mặt dưới feed (−62,5; 0; 1,6) mm. Kiểm tra khe hai bên, lưới và biên trước khi chạy.
- Target 0,9 GHz là lựa chọn thử, không suy ra từ ảnh. Dải mặc định 0,72–1,08 GHz có thể bỏ sót cộng hưởng. Chỉnh dải quét và monitor theo mục tiêu. Trở kháng tham chiếu 50 Ω không bảo đảm đường truyền hoặc anten đã phối hợp. Xác nhận bằng S11 và trở kháng đầu vào sau mô phỏng.
