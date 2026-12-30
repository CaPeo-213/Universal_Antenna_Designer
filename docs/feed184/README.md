# UAD 1.8.4 · Mạng cấp 1×8 phân cực kép

Giải nén vào thư mục riêng. Mở PowerShell tại thư mục chứa main.py với môi trường Python 3.9 x64 đã kích hoạt.

    python -m pip install -r requirements.txt
    python main.py

## Dựng trong CST Studio Suite 2024

1. Mở **RF nâng cao → Mạng cấp 1×8 • P45 / M45…**. Mặc định dùng mảng E-slot 1×8. Để dùng bản riêng, chọn Mở array.json / feed.json hoặc trong Mảng nâng cao chọn trạm gốc, 1×8 tuyến tính, chỉnh radiator và balun, tính lại rồi chọn Mạng cấp vật lý 1×8.
2. Kiểm tra kích thước bằng mm, các hình PCB và mặt cắt. Để W chính, W biến áp và L biến áp bằng 0 để tự tính. Khi nhập số dương, UAD dùng kích thước đó và tính lại trở kháng gần đúng. Các nhánh dùng chung bộ kích thước để cân bằng. Khi đổi bước phần tử cần đảm bảo cả PCB và reflector đủ dài.
3. Cấu hình đường dẫn API CST trong config/cst_config.yaml như bản trước. Nhấn Dựng trên CST 2024… và chọn tên .cst chưa tồn tại. UAD tạo dự án mới qua phiên CST kết nối và lưu mô hình. Solver không tự khởi chạy. Phương án khác là chạy macro feed.bas trên dự án Microwave Studio trống. Chỉ dùng một cách cho mỗi dự án.
4. Trong CST kiểm tra 2 cổng rời từ reflector xuống đường vi dải, 16 chân nối tới mép dưới đường U, lỗ cách điện và độ phân giải mesh. Kiểm tra mặt tiếp xúc kim loại, đặc biệt sau khi đổi PCB balun. Chạy hai kích thích riêng, lưu toàn bộ kết quả và mở .cst hoặc .s2p bằng Phân tích MIMO. Kiểm tra S11, S22, S21, phân cực thực, trường xa và pha tại từng phần tử. Monitor mặc định 3,59 / 4,215 / 4,875 GHz, dải solver 3,2–5,2 GHz. Đổi f₀ chỉ điều chỉnh đường cấp.
5. Muốn chạy lại 16 cổng độc lập, dùng Generate in CST của cửa sổ Mảng nâng cao. Thiết kế có mạng cấp không dùng trọng số hoặc góc quét từ bảng AF. Chỉnh trong cửa sổ mạng cấp chỉ áp dụng cho bản mạng cấp đó.

## Mô hình và giả định

Hai cây vi dải đối xứng về chiều dài ở mặt sau PCB, dùng reflector làm mặt đất. P1 cấp P45 cho vị trí cổng lẻ cũ, P2 cấp M45 cho cổng chẵn. Mỗi cây gồm 7 nút T qua 3 tầng, 8 tải danh định cùng trở kháng. Mỗi nhánh sau nút dùng biến áp một phần tư bước sóng có Zq = √2 × Z. Mô hình không có điện trở cách ly, đầu SMA hay mối hàn thực. Đây là thiết kế khởi đầu cho mô phỏng.

Mặc định f₀ 4,2 GHz, tải và đầu vào 50 Ω, bước 48 mm. PCB 400 × 96 mm, εr 3,55, tan δ 0,0027, đế 0,508 mm, đồng 0,035 mm, reflector PEC 436 × 100 mm. Mỗi tuyến có chiều dài tim 208 mm trên PCB, chưa gồm chân xuyên. Các đoạn uốn, tiếp giáp, đầu nối và tải anten thực có thể làm lệch biên độ và pha.

Đồ thị S11 dùng đường truyền không tổn hao và tải thuần trở, cùng kết quả cho hai cây. Không tính ghép tương hỗ, balun, ký sinh tại đoạn uốn, lỗ xuyên, mối chia, tổn hao hay bức xạ. Đồ thị này không phải kết quả CST. Mô hình CST dùng vật liệu PCB cấp riêng, các balun và radiator kế thừa giả định của mẫu v1.8.3.

## Tệp mẫu

Thư mục assets/demo/feed184 có feed.json, feed.bas, dimensions.json, routes.csv, ideal.csv và ba hình PNG. Export tạo thư mục mới với các tệp tương tự. Không có .cst đã chạy sẵn.

    python -m unittest tests.test_feed184 -v

Kiểm tra ngoại tuyến trên Linux, Qt offscreen và API giả lập. Cần xác nhận mô hình trên Windows với CST 2024 trước khi chế tạo.
