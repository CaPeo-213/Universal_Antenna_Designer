# UAD 1.8.7 • RF Circuit Simulator

Giải nén vào thư mục riêng, cài theo README ở gốc và chạy `python main.py`. Dùng Python 3.9 x64 với môi trường đã kết nối CST 2024 của UAD. Phần quét mạch chạy được khi chưa kết nối CST.

## Thiết kế đầu tiên

1. Mở **RF nâng cao → RF Circuit Simulator…**. Chọn **Thông thấp LC** và **Nạp mẫu**. Nạp mẫu đặt lại cả tham số PCB. Lưu bằng **Xuất mẫu** nếu muốn giữ thiết kế hiện tại.
2. Trong thẻ Mạch, đặt cuộn cảm đầu và cuối 3,3 nH, tụ giữa 2,7 pF. Mỗi hàng là một phần tử theo chiều từ P1 tới P2. Chọn số thứ tự hàng để di chuyển hoặc xóa. **+ Thêm** tạo điện trở cuối mạch, sau đó chọn loại cần dùng. Hỗ trợ 1–64 hàng.
3. Trong **Quét và vật liệu**, đặt khoảng quét 0,1–6 GHz, 601 điểm, hai cổng 50 Ω. Chọn điện môi và kim loại trong thư viện chung. Có thể nhập εr và tanδ. Độ dày đế, đồng, chiều dài và bề rộng đều tính bằng mm.
4. Xem **Sơ đồ nguyên lý**, **PCB và linh kiện**, **S-parameters và pha**. Thay đổi tham số rồi nhấn Enter để tính lại. Quét lại sẽ xóa phần so sánh đã mở. Pha S21 được quy về ±180°.
5. **Xuất mẫu** lưu rf.json, rf.bas, rf.s2p, rf.csv và các hình. Dùng **Mở rf.json** để khôi phục. Dữ liệu số xuất từ phép tính UAD. Nếu có so sánh thì đồ thị chứa cả hai bộ đường.

![Sơ đồ thông thấp](../../assets/demo/rf187/lowpass/schematic.png)

| Ký hiệu | Chức năng | Đơn vị |
|---|---|---|
| SR / PR | Điện trở nối tiếp / xuống mass | Ω |
| SL / PL | Điện cảm nối tiếp / xuống mass | nH |
| SC / PC | Điện dung nối tiếp / xuống mass | pF |
| TL | Đường vi dải có chiều dài và bề rộng riêng | mm |

W chính bằng 0 để tổng hợp đường theo Z cổng. W của từng TL bằng 0 để dùng W chính. Pad là đoạn dẫn ở mỗi phía của linh kiện tập trung. Khe đặt khoảng cách giữa hai mép đồng cho phần tử nối tiếp. Linh kiện xuống mass nối theo phương Z qua đế. Không tạo lỗ via hoặc footprint SMD thực.

## Mô hình và đối chiếu

UAD ghép các mạng tán xạ thuận nghịch hai cổng, dùng RLC lý tưởng và mô hình vi dải Hammerstad–Jensen với suy hao gần đúng do điện môi và điện trở bề mặt. Tắt **Tính cả đường vào/ra và pad khi quét** để loại các đoạn dẫn phụ khỏi phép tính. Các đoạn TL do người dùng thêm vẫn tham gia. Dùng mẫu π với tùy chọn này tắt để đối chiếu S21 xấp xỉ −6 dB tại 50 Ω.

Mô hình giới hạn ở mạch thụ động dạng thang tuyến tính hai cổng. Chưa mô hình hóa ký sinh vỏ linh kiện, ghép chéo, bức xạ, gián đoạn bậc rộng, phần tử chủ động hoặc phi tuyến. Mẫu phối hợp chữ L cần chỉnh theo tải thực. Đáp ứng chỉ là dự tính.

## Dựng CST 2024

Kết nối CST trong UAD, chọn **Dựng trên CST 2024…** và đặt tên dự án mới. Lệnh tạo mô hình 3D gồm mass, đế, các đoạn kim loại, LumpedElement, hai DiscretePort, dải tần và solver miền thời gian. Có thể dùng rf.bas riêng trong dự án trống. Chỉ chọn một cách dựng.

Kiểm tra đơn vị, hướng cổng, hai đầu từng linh kiện, giá trị H/F, vật liệu và lưới tại khe trước khi chạy solver. Dựng hình không tự khởi chạy solver. Sau khi chạy và lưu, chọn **So sánh .s2p / .cst…**. Chọn đơn vị và Run ID trước khi mở CST. Đảm bảo Z tham chiếu của dự án trùng UAD, đúng thứ tự cổng và có đầy đủ ma trận S. Dùng Touchstone nếu thiếu cst.results. Nét liền là UAD và nét đứt là file.

Bảy [mẫu kèm theo](../../assets/demo/rf187) gồm lowpass, highpass, bandpass, pi, match, line, stepped. Các tệp .s2p trong đó đều do UAD tính.

## Bốn tai balun ±45°

Mở **RF nâng cao → Mảng nâng cao → Kích thước / Vật liệu → Balun**. Bật **Auto Cut • Tai xuyên radiator** rồi chọn **4 tai và lỗ radiator**. Mẫu có sẵn tại [array.json](../../assets/demo/fit1851/array.json). Áp dụng và dựng sang dự án mới. Dự án .cst cũ giữ nguyên.

![Tâm tai và lỗ](../../assets/demo/rf187/tabs.png)

Các khối B13–B16 dùng chung biên dạng XY với dao cắt lỗ, bắt đầu trên đỉnh hai PCB B5 và B9. Bề rộng tai mặc định 1,6 mm, đế 0,8 mm, hở mỗi bên 0,08 mm nên lỗ là 1,76 × 0,96 mm. Khoảng hở đều là chủ ý. Có thể đặt hở bằng 0 để đối chiếu hình học. Chọn dung sai thực theo nhà gia công. Thông số **Hở mỗi bên rãnh** dành riêng cho giao điểm hai PCB đứng.

Kiểm tra trong CST bằng mặt cắt XY giữa lớp đế radiator. So sánh các khối E1_B13 đến E1_B16 với lỗ trên E1_B0. Khi cần, ẩn cổng và kim loại để tránh hình chiếu chồng lên nhau. Đường biên giữa thân và tai có thể vẫn hiện vì hai khối tiếp xúc nhau.

Chạy `python -m unittest tests.test_rf187 -v` để kiểm tra tính mạch, đọc lại Touchstone, GUI, tọa độ từ lệnh CST và gửi lệnh với API giả lập. Chưa kiểm chứng bằng CST 2024 thật.
