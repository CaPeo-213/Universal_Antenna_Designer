# UAD 1.5.2 • Microstrip Filter Designer

## Chạy trên Windows

Giải nén vào thư mục mới. Tại thư mục có main.py mở PowerShell và chạy

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_microstrip152 -v
.\.venv\Scripts\python.exe main.py
```

Nếu đã cài môi trường 1.5.1, có thể dùng lại trình thông dịch đó. Pillow giữ ở 11.3.0. Chức năng thiết kế PCB chạy độc lập với CST.

## Thử thiết kế thông dải

1. Vào **Thiết kế → Bộ lọc RF…**. Chọn BP, 2400–2485 MHz, Butterworth, 3, 50 Ω. Tính lại nếu đã đổi thông số rồi mở **Microstrip…**.
2. Chọn Hairpin và Rogers RO4003C. Với h = 0,508 mm, đồng 0,035 mm, khe 0,25 mm, kiểm tra f₀ ≈ 2442,13 MHz và W feed ≈ 1,0974 mm. Có ba chữ U và hai đầu cấp tách rời.
3. Đổi khe ghép, quan sát kích thước PCB. Khe là khoảng cách mép đồng nhập tay. Qe và k là mục tiêu của bộ lọc nên không thay đổi theo khe. Để đổi băng, bậc hay trở kháng cổng hãy trở về RF Filters.
4. Chuyển qua Interdigital để xem ba via xen kẽ. Mở PCB 3D, kéo xoay để kiểm tra mặt dưới. Đọc chiều dài theo tim đường trên tab Kích thước. Xem bảng tọa độ đồng khi cần dựng lại chính xác.

![Hairpin](Hairpin0.png)
![Via nối mass](Interdigital1.png)
![Mục tiêu ghép](Parallel_Coupled2.png)

## Chuyển mạch LC hoặc RLC sang PCB

Chọn LP trong RF Filters. Tần số cao của dải là tần số cắt. Mở trực tiếp Microstrip để dùng LC lý tưởng. Để dùng linh kiện đã chọn, đi theo **Linh kiện Pro… → Tạo mạch RLC… → Vi dải…**. Giữ số nhánh bằng bậc lọc, bắt đầu từ L nối tiếp rồi xen kẽ C xuống mass. Có thể dùng nhánh RL_CP hoặc RC_LS. Chỉ lấy L và C chính, bỏ điện trở tổn hao và ký sinh. Điện trở rời hoặc cấu trúc khác sẽ bị từ chối.

| Cấu trúc | Nguyên tắc và giới hạn |
|---|---|
| Stepped Impedance LP | L thành đoạn Z cao, C thành đoạn Z thấp. Góc gần đúng theo radian là ωL/Z cao và ωCZ thấp. Ưu tiên đoạn ngắn, xem cảnh báo khi góc lớn. |
| Open Stub LP | Giữ đoạn Z cao cho L. C thành stub hở với góc atan(ωCZ thấp) và bù đầu hở. Tính cả đoạn qua nút T. |
| Hairpin | Gấp cộng hưởng nửa bước sóng dẫn thành U, đảo hướng xen kẽ. |
| Interdigital | Cộng hưởng một phần tư bước sóng dẫn, nối mass xen kẽ. |
| Parallel Coupled | Đường nửa bước sóng dẫn đặt lệch nửa chiều dài, ghép dọc cạnh. |
| Open Stub Notch | Các stub hở một phần tư bước sóng dẫn tạo điểm chặn tại f₀ khi hệ số dài bằng 1. |
| Short Stub | Các stub ngắn mạch một phần tư bước sóng dẫn, trở kháng nhánh cao tại f₀ khi hệ số dài bằng 1. |

Hai mẫu cuối chỉ dùng số nhánh và tần số tham chiếu của nguồn. Với HP, tần số tham chiếu là mép thấp. Short Stub không tương đương bộ lọc thông cao gốc. Với BP, f₀ là trung bình nhân hai mép.

![Đổi LC](Stepped_Impedance_LP0.png)
![Đáp tuyến lý tưởng](Stepped_Impedance_LP2.png)

## Đọc kết quả

- Mô hình quasi-static Hammerstad–Jensen có hiệu chỉnh độ dày đồng. W được tìm bằng chia đôi. λg tính theo ε hiệu dụng. Hệ số dài tác động đến đoạn lọc. Preset vật liệu chỉ là giá trị ban đầu, dùng Custom theo stackup thực.
- Với ba mạch ghép, FBW = (f cao − f thấp)/f₀, Qe vào và ra bằng hệ số g đầu và cuối chia FBW với tải chuẩn bằng nhau. k giữa hai cộng hưởng kề nhau bằng FBW/√(gᵢgᵢ₊₁). Đây là phép gần đúng băng hẹp. Cần quét khe, chiều dài và vị trí cấp trong CST để đạt băng yêu cầu. Chưa tự tìm khe theo k.
- Bốn mạch còn lại có S11, S21 ước lượng bằng ma trận ABCD đường truyền lý tưởng. Chưa tính suy hao, tán sắc, ghép ngoài ý muốn, điện cảm via, góc uốn, bước nhảy và ký sinh nút T. tanδ dùng cho macro CST. Không dùng S2P này làm số đo.
- Giới hạn gia công là ngưỡng cảnh báo sơ bộ. Kiểm tra khe, bề rộng, vành via và dung sai với nhà sản xuất. Chưa có solder mask, đầu nối, Gerber hay file khoan sản xuất.

## Xuất và kiểm tra

**Xuất PCB / DXF / VBA…** tạo thư mục mới, tự thêm số khi trùng. Mở lại bằng **Mở microstrip.json…**. Có sẵn [bảy mẫu](../../assets/demo/microstrip152) trong mã nguồn.

- layout.dxf dùng mm. Kiểm tra kích thước board khi nhập CAD. dimensions.csv, copper.csv, ports.csv và vias.csv lưu kích thước và tọa độ. GUI xuất thêm PNG của ba góc xem. line_estimate.csv và line_estimate.s2p chỉ có khi tính được mô hình đường truyền.
- Tạo dự án Microwave mới trong CST 2024, mở trình soạn macro VBA, đưa toàn bộ microstrip.bas vào một module trống rồi chạy Main một lần. Macro tạo vật liệu, board, đồng, via dạng trụ đặc nếu có, hai discrete port, biên mở và dải quét. Không tự chạy solver.
- Trước khi chạy solver, kiểm tra đơn vị mm/GHz, tiếp xúc via với mass, hai cổng từ mass lên đường cấp, vùng lưới tại khe và bề rộng đường hẹp nhất. Xem S11 và S21, điều chỉnh chiều dài để dịch tần số rồi quét khe và ghép đầu vào/ra. Mỗi lần thử dùng dự án trống để tránh trùng tên. Macro cần kiểm tra trên CST thật.

## Tài liệu mô hình

[Qucs • Microstrip line](https://qucs.sourceforge.net/tech/node75.html) · [Rogers • RO4000 series](https://www.rogerscorp.com/-/media/project/rogerscorp/documents/advanced-electronics-solutions/english/data-sheets/ro4000-laminates-ro4003c-and-ro4350b---data-sheet.pdf)
