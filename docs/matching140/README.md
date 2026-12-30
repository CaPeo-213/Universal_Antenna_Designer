# UAD 1.4.0 · Matching Network Designer

Giải nén sang thư mục mới, mở PowerShell tại thư mục chứa main.py. Dùng Python 3.9.13 x64 cho môi trường CST 2024 của dự án. Nếu đang dùng môi trường v1.3 đã kích hoạt, bỏ qua hai dòng đầu.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest tests.test_matching140 -v
python main.py
```

## Thư viện

Nhấn Ctrl+L. Tìm edge_minkowski rồi pro_slot_patch_u. Cả hai dùng cùng nền sáng, màu kim loại vàng, điện môi xanh, điểm cấp nguồn đỏ và cổng thứ hai màu lam. TOP và BOTTOM giữ cùng hệ trục XY để so lớp. FRONT là hình chiếu XZ từ phía −Y, không phải mặt cắt vật liệu. Với anten dây đứng, hãy xem FRONT hoặc 3D Model. Tab BOTTOM luôn có, kể cả khi không có đồng mặt sau. Lăn chuột để zoom tại con trỏ, kéo nút giữa để dịch, nhấp đúp nút giữa để đặt lại.

Hàng thông số giữ nguyên vị trí. Với 42 mẫu phẳng Pro, sửa giá trị rồi nhấn Tính lại. Khi hàng bị khóa, dùng Open Designer để chỉnh theo họ anten. Hình chiếu dùng chung hình học với Array Pro. Các đường tròn được xấp xỉ bằng đa giác và hình chiếu cạnh dùng bao lồi từng khối.

![Minkowski Edge](edge_minkowski.png)
![U Slot](pro_slot_patch_u.png)

## Phối hợp trở kháng

Vào **Thiết kế → Phối hợp trở kháng…** hoặc chọn **Matching…** trong thư viện để lấy f₀ của mẫu. Hình học không tự cung cấp trở kháng. Giá trị 25 − j15 Ω khi mở là ví dụ. Nhập Z tải tại mặt phẳng nối anten hoặc nạp S11 phức từ CST/VNA đã quy chiếu về mặt phẳng đó.

1. Chọn f₀ (GHz), trở kháng nguồn thực Z₀ (Ω), kiểu L, π hoặc T. Với tải nhập tay, R và X giữ cố định trong dải quét. Quét ±30% tương ứng 0,7–1,3 lần f₀.
2. Nhấn **Tính mạng phối hợp**, chọn nghiệm, xem S11, Smith Chart và Sơ đồ mạch. Các nhánh đi từ nguồn đến anten. Nhánh song song nối xuống mass. L dùng nH, C dùng pF. Nhánh có điện kháng hoặc điện nạp yêu cầu bằng 0 được lược bỏ.
3. Chỉnh cột Giá trị theo linh kiện đang có, nhấn **Áp dụng giá trị linh kiện**. Chuyển nghiệm hoặc tính lại sẽ thay giá trị sửa tay. Hãy xuất trước nếu cần giữ.
4. **Xuất kết quả…** tạo thư mục Matching mới với matching.json để mở lại, components.csv theo thứ tự lắp, response.csv, matched.s1p của đầu vào sau phối hợp, S11.png, Smith.png và circuit.png. Nạp matched.s1p như tải mới sẽ thêm một tầng phối hợp. Để sửa mạng trước, dùng **Mở matching.json…**.

![Đồ thị S11](s11.png)
![Smith](smith.png)
![Mạch](circuit.png)

## Thử với dữ liệu mẫu

Trong assets/demo/matching140, example.s1p và load.csv là hai biểu diễn của cùng một tải tổng hợp. Mở từng file ở f₀ = 3,8 GHz, Z₀ = 50 Ω. Z tải phải là 25 − j15 Ω, S11 trước phối hợp xấp xỉ −8,38 dB. Mạng L nghiệm đầu có C song song khoảng 0,838 pF rồi L nối tiếp khoảng 1,675 nH. Zin lý tưởng gần 50 + j0 Ω. Thử đổi C thành 1 pF và kiểm tra điểm Smith dịch khỏi tâm. Mở example_pi/matching.json để xem ví dụ π.

S1P hỗ trợ Touchstone 1 một cổng, một điểm mỗi dòng, Hz/kHz/MHz/GHz, S RI, S MA hoặc S DB với pha theo độ và trở kháng tham chiếu thực dương. Phần mềm đổi S sang Z theo R trong file rồi tính lại S theo Z₀ bạn chọn. CSV có dòng tiêu đề và đúng ba cột GHz,R,X phân cách bằng dấu phẩy, dấu chấm thập phân. Cần ít nhất hai điểm tăng dần, R > 0, |S11| < 1. Không dùng file chỉ có S11 dB thiếu pha. Chỉ nội suy tuyến tính R và X tại f₀ trong dải dữ liệu.

## Giới hạn

Mô hình L/C lý tưởng không xét ESR, ký sinh, tự cộng hưởng, đường truyền hay dung sai. Q là tham số thiết kế để chọn điện trở trung gian, không phải Q linh kiện. Với π dùng min(Z₀,1/Re(Y tải))/(1+Q²), với T dùng max(Z₀,Re(Z tải))×(1+Q²). Hai cực tính được thử cho mỗi cấu hình. Không đảm bảo tối ưu băng rộng.

Dải −10 dB chỉ tính đoạn liên tục chứa f₀ trong miền quét, nội suy ngưỡng theo dB. Nếu chạm biên dữ liệu, cần mở rộng miền quét để biết băng thông. Đồ thị S11 giới hạn ở −65 dB, số và CSV ở −160 dB để tránh log(0). Đây là giới hạn số, không phải kết quả đo. Module chạy ngoại tuyến, chưa tự đặt linh kiện hoặc chạy solver trong CST. Kiểm chứng với mô hình linh kiện thực và VNA trước khi chế tạo.
