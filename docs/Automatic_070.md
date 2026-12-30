# UAD 0.7.0 • Automatic Antenna Design

Mở **Thiết kế → Auto Design…** trên thanh công cụ. Có thể tính và xem hình khi chưa kết nối CST. Cài đặt theo README.md trong thư mục chứa main.py.

![Giao diện chọn anten](Automatic_070.png)

Từ v0.7.1, tab **Vật liệu** cho phép chọn kim loại, mặc định Copper trong Auto Design. Xem [tối ưu với CST](Optimization_071.md).

## Thử trong 1 phút

1. Giữ f₀ = 3,8 GHz, băng thông 100 MHz, gain tối thiểu 5 dBi, S11 tối đa −15 dB. Chọn FR4, εr = 4,3, tanδ = 0,02, đế 1,6 mm và đồng 0,035 mm.
2. Bấm **Tính và chọn anten**. Patch chữ nhật có L × W khoảng 18,5493 × 24,2317 mm, đường cấp rộng 3,1118 mm. Bảng X/Y/Z cho kích thước phủ bì 37,7493 × 43,4317 × 1,6700 mm, bao gồm đế và hai lớp kim loại.
3. Thử Max Z = 2 và Max Y = 41 mm. Bấm tính lại. Patch chữ nhật vượt Y, patch tròn đường kính đế khoảng 40,5867 mm được chọn. Chọn từng dòng để xem hình 2D/3D và thông số chi tiết.
4. Chọn **Lưu thiết kế + bảng chọn**. Mỗi lần lưu tạo một thư mục riêng trong `antenna_designs` thuộc thư mục dự án. Mở `design.json` trong Simulation Setup. File `selection.json` ghi đầu vào, phương án đề xuất, phương án thực chọn, dải tần, kích thước và lý do loại.
5. Để chuyển thẳng cả dải tần, kết nối bằng **CST → Connect CST** trước khi mở Auto Design. Chọn dòng hợp lệ và bấm **Simulation Setup…**. UAD lưu một bộ mới, nạp thiết kế và đặt 3,75–3,85 GHz. Kiểm tra vị trí cổng, dải quét, biên, lưới, monitor và vật liệu trước khi chạy solver. Mở riêng design.json về sau sẽ dùng dải mặc định của Simulation Setup, cần đối chiếu selection.json.

## Quy tắc chọn

| Điều kiện | Mẫu được xem xét |
|---|---|
| Đa hướng XY | Dipole theo Z hoặc monopole theo Z với mặt đất |
| Broadside, PCB | Patch chữ nhật hoặc tròn |
| End-fire | Yagi-Uda theo +X |
| Định hướng | Hai loại patch và Yagi-Uda |

- Tất cả mẫu dùng phân cực tuyến tính và cổng tham chiếu 50 Ω. Hình tròn của patch không tạo ra phân cực tròn tự động.
- Giới hạn bằng 0 bỏ qua trục tương ứng. Kích thước kiểm tra theo trục dựng mô hình, không tự xoay, chưa tính đầu nối, vỏ và giá đỡ. Không có mẫu phù hợp thì xem lý do từng dòng trước khi thay đổi yêu cầu.
- Khi ưu tiên theo gain, mục tiêu ≤ 3 dBi ưu tiên dipole, trên 3 và dưới 8 dBi ưu tiên patch chữ nhật, từ 8 dBi ưu tiên Yagi. Với Yagi, khởi tạo 1, 3 hoặc 5 director theo mốc 8 và 11 dBi, giảm dần nếu vượt Max X. Các mốc là quy tắc xếp hạng nội bộ, không dự báo gain. Chế độ gọn nhất giảm max(X,Y,Z), chế độ thấp nhất giảm Z. Khi bằng nhau dùng thứ tự theo gain.
- Các bộ tính cũ tính lại kích thước tại f₀. Ở v0.7.0 anten thanh dùng PEC, bán kính 0,004 λ và khe cấp 0,008 λ với λ = 299,792458 / f₀ (mm khi f₀ tính bằng GHz). Monopole có mặt đất vuông cạnh λ/2. Độ dày và điện môi ở tab PCB chỉ áp dụng cho patch.
- Băng thông đặt hai biên đối xứng quanh f₀. S11 là chỉ tiêu lưu để đối chiếu sau mô phỏng. Chưa tự phối hợp trở kháng, tối ưu toàn sóng hoặc xác nhận chỉ tiêu RF. Kiểm tra lại hằng số vật liệu ở tần số sử dụng, đặc biệt với đế dày so với bước sóng.
- Phần chọn tự động giới hạn ở năm họ trên. Các mẫu fractal, khe và luồng PDF → CST vẫn truy cập qua Antenna Library và Research.

## Kiểm thử ngoại tuyến

Chạy tại thư mục chứa main.py với môi trường đã cài requirements.txt.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_automatic -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```
