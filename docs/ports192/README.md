# UAD v1.9.2 · Advanced Port & Boundary

Vào **Mô phỏng → Port & Boundary** hoặc **Simulation Control Center → Điều khiển → Port & Boundary**. Xem [cài đặt](../../README.md) và [kết nối CST](../control190/README.md). Hình dưới đây chụp giao diện thử ngoại tuyến.

![Bảng 16 cổng](ports.png)

## Thử trong UAD khi chưa mở CST

1. Nhấn **Mẫu 1×8**. UAD dựng lại dữ liệu từ `assets/demo/fit1871/1x8/array.json`. Kiểm tra 16 dòng. P45 lấy số lẻ 1–15, M45 số chẵn 2–16 theo thứ tự cổng mẫu. Mô hình khác phải xác nhận ánh xạ trước khi gán nhóm.
2. Nhấn **Nhóm P45** hoặc **Nhóm M45**. Nhấn **Kiểm tra**, xem danh sách cổng trong nhật ký. Có thể nạp lại [P45.json](P45.json) hoặc [M45.json](M45.json) sau khi mở mẫu. Cấu hình cổng lưu riêng, không chứa hình học.
3. **Xử lý Touchstone** với `assets/demo/multiport188/network.s16p` (dữ liệu tổng hợp). Thư mục `projects/ports192/<thời gian>` chứa cấu hình, mạng đã hiệu chỉnh và waves.csv. Trong mỗi case, a là sóng tới và b là sóng ra phức. Cửa sổ phân tích hiển thị mạng S, còn đáp ứng từng case ở CSV.
4. Để thử hai cổng, giữ Ctrl chọn hai dòng, nhấn **Chỉ bật dòng chọn** và chuyển sang **Simultaneous**. Đặt biên độ 1 và pha 0°, 90° rồi xử lý lại. Đổi sang **Differential** để dùng hai trọng số đối dấu. Hai phân cực ±45° trên cùng anten không mặc nhiên là một cặp vi sai. Chỉ ghép các đầu vật lý phù hợp.
5. **Bật tất cả** để khôi phục. Nhấn **Xem History** rồi xuất gói lệnh. geometry.txt gồm biên và cổng, mỗi excite_*.txt là cấu hình kích thích độc lập. Không chạy tất cả lệnh cấu hình liên tiếp trước một lượt giải vì lựa chọn sau sẽ thay lựa chọn trước.

## Thao tác và quy ước

- Chỉnh trực tiếp tên, Ω, nhóm, biên độ tuyến tính, pha theo độ. Số cổng theo thứ tự dòng từ 1. Tên dùng chữ, số, khoảng trắng và các ký tự _ . + -. Nút đặt tên tự động thay các nhãn hiện tại. Tắt một cổng chỉ loại nó khỏi tập kích thích, không xóa cổng vật lý.
- **Sửa XYZ / mặt** mở thư viện sáu kiểu. Tọa độ theo mm. Discrete đặt giữa A và B. Differential trong thư viện là một cổng rời giữa hai dây, khác chế độ kích thích hai cổng vi sai. Đặt chiều A→B và kiểm tra dấu theo hướng mong muốn. Có thể lấy tâm mặt đầu hoặc cuối của khối dẫn Brick / Extrude được nhận diện từ UAD.
- Waveguide và Multi-mode dùng A làm tâm, W và H theo hai trục còn lại thứ tự XYZ, ví dụ Xmin dùng Y và Z. B không dùng. Z của cổng modal do solver xác định. Reference plane gửi tới CST theo giá trị có dấu của người dùng. Multi-mode cần ít nhất hai mode.
- Coaxial Feed tạo hai hình trụ PEC đồng trục A→B, bán kính pin W, bán kính trong vỏ H, vỏ dày 0,1 mm. Cổng rời xuyên tâm tại A. Vùng giữa dùng môi trường sẵn có. Kiểm tra nối mass, tiếp xúc đầu pin, khe khoét và vật liệu trước khi giải. Công cụ không tự cắt lỗ xuyên PCB.
- Với Floquet, chọn **Unit Cell XY**, đặt một cổng cho mỗi mặt Z cần dùng, hướng Zmin hoặc Zmax. CST xác định mặt từ biên. Đặt góc quét, mode và solver tương thích trong CST. Phần xem 3D chỉ minh họa vị trí cổng, không biểu diễn trường hoặc khẩu độ Floquet.
- Biên có open, expanded open, electric, magnetic, periodic, unit cell và đối xứng điện/từ theo trục. Chọn hai biên tuần hoàn cùng loại trên cùng trục. Với airbox thủ công dùng open, nhập khoảng trống riêng từng mặt. Sau khi đổi từ thủ công sang tự động, kiểm tra lại Background của dự án cũ.
- Tính hiệu chỉnh trên mạng S từ Touchstone 1–32 cổng có cùng Z thực và một mode/cổng. De-embed dương loại bỏ đoạn đường truyền phối hợp, không tổn hao, với ε hiệu dụng cố định. Dịch mặt phẳng trước khi chuẩn hóa lại theo Z xuất. Tránh dịch hai lần nếu đã đặt Reference plane trong CST. Mạng một cổng chỉ xuất tệp.

## Chạy CST 2024 trên dự án thử

1. Kết nối CST qua Simulation Control Center. Đọc thiết kế JSON của UAD hoặc dùng mẫu 1×8. Kiểm tra biên và các cảnh báo. **Dựng dự án CST mới** tạo file tên mới từ hình học đã đọc, thay các khối cổng rời và biên cũ. Thao tác này không mang theo sửa đổi thủ công bên CST. Với file có sẵn chỉ thêm cổng khi chắc chắn mô hình chưa có cổng. **Áp dụng biên** và **Áp dụng kích thích độc lập** chỉ thay phần tương ứng trên dự án đích. Nếu CST từ chối lệnh, kiểm tra phần History đã nhận trước khi thử lại.
2. Dùng bản sao đã lưu, kiểm tra số và thứ tự cổng, solver, mesh, đơn vị, license và dự án đích. Chọn Single, số 1. Nhấn **Chạy độc lập CST** ở thẻ 03. Đây là lệnh giải đồng bộ, có thể giữ giao diện bận và ghi đè kết quả trong dự án. Sử dụng Stop của CST khi cần. CSV từng lượt dùng tần số theo đơn vị gốc của CST. Kiểm tra Messages và kết quả thực tế trước khi chạy nhiều cổng.
3. **All** với toàn bộ cổng bật gửi một lượt All. **Selected** dùng các dòng bật. **Port Group** lọc theo tên nhóm. Các chế độ độc lập loại các cổng tắt hoặc biên độ 0. Tập con được chạy lần lượt, xuất cột S mỗi lượt. Nếu tạo dự án mới cho nhóm, cấu hình ban đầu dùng All. Dùng Chạy độc lập CST để giải lần lượt các cổng trong nhóm. Lệnh kích thích trong CST không thay tọa độ hoặc đặt trọng số pha.
4. **Simultaneous** và **Differential** dùng chồng chập b = S·a trên mạng tuyến tính. Chạy All, xuất Touchstone đầy đủ từ CST rồi chọn lại các dòng và chế độ trong UAD. Differential giữ biên độ và pha cổng đầu, cổng thứ hai bằng đối của cổng đầu. Không có thao tác tạo trường xa tổng hợp hay kích thích pha trực tiếp trong solver ở bản này.
5. Các kiểm tra tiếp xúc áp dụng cho hình học UAD đọc được, gồm Brick và Extrude với phép trừ đơn giản. Cảnh báo ngược hướng dựa trên trục khai báo. Nguy cơ ngắn mạch được phát hiện khi hai đầu thuộc cùng một khối dẫn. Kiểm tra thủ công các phép Boolean phức tạp, vật liệu lạ, hình trụ, mô hình CAD và các thay đổi trong CST.

## Xác minh

Chạy `python -m unittest tests.test_ports192 -v`. Bộ kiểm thử dùng dữ liệu mẫu, PySide6 và API giả lập. Phải kiểm chứng lệnh History theo solver và service pack CST 2024 trên máy thực, đặc biệt Floquet, nhãn cổng, đối xứng, khoảng trống và lệnh điều khiển từng nguồn.
