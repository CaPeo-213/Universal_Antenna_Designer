# MIMO Designer · UAD 1.8.0

Bản này phát triển trực tiếp từ 1.6.2. Dùng môi trường cũ hoặc chạy lệnh cài đặt trong README ở thư mục chính. Giữ dự án cũ trong thư mục riêng. Chạy python main.py và chọn **RF nâng cao → MIMO Designer…**.

## Thử với anten 3,8 GHz

1. Mở assets/demo/mimo180/patch4/mimo.json. Mẫu gồm 4 patch chữ nhật, hai hàng, khoảng cách tâm 60 mm, góc xoay xen kẽ, cổng 50 Ω và dải 3,6–4 GHz. Các thông số này là ví dụ ban đầu. Thư mục demo còn có dipole2 và circular8.
2. Chọn số cổng 2–16. Mỗi phần tử có một cổng và dùng cùng một mẫu kích thước tính theo f₀. Tần số tính theo GHz, vị trí tính theo mm. Phần tử sử dụng thông số vật liệu và hình học mặc định trong thư viện UAD. Z cổng là trở kháng tham chiếu của discrete port, không tự thiết kế lại đường cấp.
3. Chọn tuyến tính, hai hàng hoặc vòng tròn. Với vòng tròn, bước là dây cung nối hai tâm liên tiếp. Nhấn Cập nhật mô hình. Chuyển sang Tùy chỉnh để sửa tọa độ X, Y và góc quanh Z theo từng hàng. Chế độ này lấy vị trí từ bảng vừa cập nhật. Xoay monopole quanh trục Z không làm đổi hướng trục bức xạ.
4. Kiểm tra mặt bằng, mô hình 3D và khoảng cách. E1 tương ứng P1, E2 tương ứng P2. Mặt bằng dùng bao lồi từng khối. Phép kiểm tra chạm dùng hộp bao định hướng, có thể chặn một số cấu hình sát nhau. Mỗi patch có substrate và ground riêng. Chưa hỗ trợ bo chung hoặc phần tử khác loại trong cùng thiết kế.
5. Xuất bộ thiết kế để lưu vào thư mục mới. mimo.json mở lại được trong UAD. ports.csv chứa vị trí và hai đầu mỗi cổng. pairs.csv liệt kê khoảng cách theo mm và λ₀ cùng tên Sij cần đọc. mimo.bas là macro CST tạo hình học, cổng và yêu cầu kích thích tất cả các cổng. Các CSV không chứa dữ liệu mô phỏng.
6. Hoặc chọn Tạo dự án CST… và một đường dẫn .cst mới. UAD dùng API CST đã cấu hình trong config/cst_config.yaml. Lệnh này không chạy solver. Xem lại vật liệu, tiếp xúc cổng, biên, lưới và kích thích từng cổng. Kiểm tra cả Sii và Sij trong 1D Results sau khi chạy. Có thể dùng Tính toán / GPU → Chạy GPU dự án CST đang mở… sau khi rà soát HF Time Domain. Kiểm tra solver log để xác nhận GPU.
7. Chạy python -m unittest tests.test_mimo180 -v để kiểm tra ngoại tuyến.

## Lộ trình người dùng đề xuất

| Bản | Nội dung |
|---|---|
| 1.8.0 | MIMO Designer |
| 1.8.1 | ECC, DG, TARC, MEG |
| 1.8.2 | Anten phân cực kép |
| 1.8.3 | Anten mảng nâng cao |
| 1.8.4 | Thiết kế mạng cấp nguồn |
| 1.8.5 | Power Divider Designer |
| 1.8.6 | Coupler & Balun Designer |
| 1.8.7 | RF Circuit Simulator |
| 1.8.8 | Phân tích mạng nhiều cổng |
| 1.8.9 | Hoàn thiện RF Workbench |

Phạm vi bản này là thiết kế và chuyển mô hình. ECC, DG, TARC, MEG và các mục tiếp theo chưa được triển khai trong MIMO Designer. Không suy ra hiệu năng MIMO từ khoảng cách tâm.

## Kiểm thử bản phát hành

Qt offscreen trên Linux, nhóm test_mimo180, test_gpu162, test_gpu160 và test_array130 đạt 116/117 bài. Bài CUDA vật lý được bỏ qua vì không có CuPy. Cả 7 bài MIMO đều đạt. Đã kiểm tra xuất macro và đánh số cổng, chưa chạy macro hoặc solver trên CST 2024 thật. Chưa chạy toàn bộ các module khác.
