# Universal Antenna Designer v0.5.0 • Fractal Designer

## Cập nhật từ v0.4.3

Lưu công việc, đóng ứng dụng và sao lưu mã nguồn. Giải nén vào thư mục tạm. Sao chép nội dung bên trong UAD_v0.5.0_Update vào thư mục chứa main.py, gộp các thư mục và thay tệp cùng tên. Nếu đã sửa config/app_config.yaml, giữ lại tùy chỉnh và chỉ đổi version thành "0.5.0". Dùng lại .venv của v0.4.3.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m unittest tests.test_fractal -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Mở thiết kế

Ctrl+L → Fractal → chọn Minkowski Dipole hoặc Hilbert Dipole → Open Designer. Khi đổi Template, các trường trở về mặc định của mẫu mới. Lưu JSON trước khi đổi. Thư mục assets/demo có demo_minkowski_0.json đến demo_minkowski_2.json và demo_hilbert_0.json đến demo_hilbert_3.json. Bậc 0 của cả hai là lưỡng cực thẳng để đối chiếu.

![Minkowski bậc 2 và khe cấp nguồn](Minkowski.png)

![Hilbert bậc 3 trong không gian](Hilbert.png)

## Cách đọc kích thước

Hai nhánh là các dải dẫn đối xứng qua mặt phẳng YZ trong không gian tự do, không có đế điện môi, ground, cáp hoặc balun. Màu xanh và cam phân biệt hai nhánh, cả hai cùng dùng PEC hoặc Copper.

- Bậc n cho 8ⁿ đoạn mỗi nhánh Minkowski. Hilbert có 4ⁿ đoạn mỗi nhánh, gồm một đoạn từ khe cấp nguồn đến đường Hilbert.
- Automatic chọn bước lưới theo (0,475 × λ₀ − khe) / (2 × số đoạn mỗi nhánh), với λ₀ = 299,792458 / f tính bằng mm khi f nhập theo GHz. Đây là quy ước khởi tạo chiều dài đường tâm. Ghép điện từ giữa các đoạn có thể làm cộng hưởng thay đổi đáng kể. Tần số nhập chỉ là mục tiêu ban đầu.
- Manual giữ Grid step theo mm khi đổi tần số. Đổi Order khi giữ bước sẽ thay đổi cả chiều dài và kích thước bao. Bề rộng phải nhỏ hơn bước, nếu không hãy giảm bề rộng hoặc tăng bước. Tăng bậc có thể làm tăng thời gian dựng hình và yêu cầu lưới mịn hơn.
- Bảng bên dưới dùng mẫu 2,45 GHz, khe 1 mm, rộng 0,2 mm, dày 0,035 mm. Kích thước bao gồm mép dải. Chiều dài mỗi nhánh đo trên đường tâm đến đỉnh lưới cuối.

| Mẫu | Đoạn mỗi nhánh | Bước (mm) | Bao X × Y (mm) |
|---|---:|---:|---:|
| Minkowski 2 | 64 | 0,446274 | 15,480768 × 4,662740 |
| Hilbert 3 | 64 | 0,446274 | 8,340384 × 3,323918 |

## Kiểm tra trên CST Studio Suite 2024

1. Bắt đầu bằng demo_minkowski_1.json. Xem 2D, khe, 3D và VBA. Chọn Save Design JSON để lưu bản riêng.
2. Nếu chỉ dựng hình, dùng Connect CST và New Project trước khi mở Designer. Chọn Generate Geometry in CST trên project trống. Mong đợi hai solid UAD_Fractal:Left và UAD_Fractal:Right. VBA gộp các đoạn chồng tại góc trong từng nhánh. Nếu ứng dụng báo lỗi lịch sử, lưu nội dung lỗi và kiểm tra lệnh Solid.Add đầu tiên. Tránh chạy lại trên project đã dựng dở.
3. Để mô phỏng, dùng Connect CST → Thiết kế → Thiết lập mô phỏng → Open Design JSON. Chọn tên project mới. Setup tự dựng cả hai nhánh và một discrete port. Với khe mặc định, kiểm tra P1 (−0,5; 0; 0) và P2 (+0,5; 0; 0) mm trên hai mặt đầu. Kiểm tra trở kháng tham chiếu 50 Ω, biên mở, lưới tại khe và khoảng cách giữa các dải trước khi chạy.
4. Dải mặc định 1,96–2,94 GHz có thể chưa chứa cộng hưởng. Nếu cần, mở rộng dải, xem lại S11 và đặt monitor tại tần số cần khảo sát. Dùng Result Viewer và Farfield Viewer để đọc kết quả sau khi solver hoàn tất. Dùng Automatic Report với JSON đã lưu để xuất thông số thiết kế.
5. So sánh các bậc theo cùng vật liệu, khe, bề rộng và tiêu chí lưới. Phân biệt kích thước bao nhỏ với hiệu suất bức xạ thực tế. Không suy ra độ lợi, hiệu suất hay số băng hoạt động từ hình học.
