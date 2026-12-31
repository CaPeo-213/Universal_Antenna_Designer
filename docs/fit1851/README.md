# UAD 1.8.5.1 · Khớp balun và vật liệu RF

Giải nén riêng. Giữ bản sao config/materials.json nếu đã thêm vật liệu riêng. Có thể chép thư viện cũ vào bản mới sau khi sao lưu. Tại thư mục có main.py, kích hoạt môi trường Python của UAD rồi chạy

    python -m pip install -r requirements.txt
    python main.py

## Khớp hai balun

Mở RF nâng cao → Mảng nâng cao → Kích thước / Vật liệu… → Balun. Chọn Phóng to khớp balun để xem bao lắp. Đường chấm là cao độ chung. Vệt cam biểu diễn phần kích thước cần chừa cho đường dẫn.

- Đặt Khe đặt tay bằng 0 để tự tính. Rộng rãnh = dày PCB + dày lớp dẫn ở mặt đi qua khe + hai lần độ hở mỗi bên. Tâm rãnh lệch nửa chiều dày lớp dẫn về phía tương ứng.
- Mặc định 0,8 + 0,035 = 0,835 mm. Hai rãnh cùng kết thúc ở Z = 23,5 − 3,75 = 19,75 mm. Độ hở ngang bằng 0 là giá trị danh định cho mô hình. Trước khi làm PCB, đặt độ hở theo dung sai thực tế.
- Khe giữa hai balun và Auto Cut tại radiator là hai phần riêng. Nếu tai làm đứt cánh E-slot, giảm chiều rộng tai hoặc độ hở Auto Cut và kiểm tra lại vùng tiếp xúc.
- Khi mở JSON cũ chưa có trường joint, khe mặc định 1,1 mm được chuyển sang tự tính. Các kích thước khe đặt tay khác được giữ. Nếu cần giữ đúng 1,1 mm, nhập lại ở Khe đặt tay. Lưu thiết kế mới và dựng dự án CST mới. File .cst cũ không tự thay đổi.

## Vật liệu

RF nâng cao → Quản lý vật liệu… cho phép xem và thêm điện môi, kim loại. Đóng và mở lại công cụ thiết kế sau khi sửa thư viện.

- Trạm gốc → Kích thước / Vật liệu… → Vật liệu. Chọn đế radiator, đế balun độc lập hoặc theo radiator, kim loại radiator, kim loại balun và reflector. Hai đế dùng chung thông số độ dày.
- Mạng cấp và Wilkinson có lựa chọn điện môi và kim loại cho PCB. Mô hình đường truyền lý tưởng không tính suy hao kim loại. Mạch cấp nhận vật liệu phần anten từ mẫu mảng đã chọn.
- Anten phân cực kép có kim loại phần tử và reflector riêng. Đế chỉ áp dụng cho Dual Patch. MIMO Designer và mảng thư viện thay vật liệu trên hình học hiện có, không tự tối ưu lại kích thước. Điện môi chỉ có tác dụng khi có khối đế.
- Phân tích MIMO đọc ma trận S có sẵn. Phải dựng lại và chạy solver để có kết quả ứng với vật liệu mới.
- Các trường εr và tan δ được lưu theo giá trị trong mẫu có ô nhập tay. Vật liệu tham chiếu theo tên cần tồn tại trong thư viện trên máy đích.

Thử assets/demo/fit1851/array.json với mảng 1×8, radiator FR4, đế balun Rogers RO4003C, đường dẫn Copper, reflector Aluminum. Kiểm tra các khối E1_B5 và E1_B9 tại khe giao. Chạy python -m unittest tests.test_fit1851 -v để thử hình học và vật liệu xuất ra. Đã thử trên Linux Qt offscreen, chưa đối chiếu trực tiếp với CST 2024 trên Windows.
