# UAD v1.6.2 — GPU cho anten và bộ lọc

## Chạy thử trên Windows

Giải nén vào thư mục mới, giữ bản cũ để so sánh. Tại thư mục có main.py, tạo môi trường hoặc dùng môi trường v1.6.1 đã có đủ thư viện. Kiểm tra đường dẫn CST 2024 trong config/cst_config.yaml.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_gpu162 -v
.\.venv\Scripts\python.exe main.py
```

## Hai cửa sổ CST và Frontend License Released

Ảnh v1.6.0 hiển thị batch đang chạy. Trước đây UAD tạo một DesignEnvironment để dựng mô hình rồi đóng project và chạy CST Design Environment.exe với -m -r -withgpu. Phiên dựng hình có thể vẫn mở. Thông báo trong ảnh cho biết CST giải phóng giấy phép giao diện trong lúc batch chạy. Nếu tiến độ vẫn tăng, có thể để lượt chạy hoàn tất. Retrieve License dùng khi cần mở khóa giao diện và giấy phép còn khả dụng. Không chọn Exit để ẩn thông báo khi solver đang chạy. Kiểm tra CST Messages, solver log và kết quả trước khi kết luận GPU hoạt động.

**Cách thử một phiên** trong Tính toán / GPU → Cấu hình GPU toàn hệ thống… bật Yêu cầu GPU cho CST Time Domain, chọn 1 GPU và API cùng phiên CST • thử nghiệm. Đóng và mở lại hộp thoại tối ưu để nạp thiết lập. Có thể chọn trực tiếp trong các hộp thoại mô phỏng, tối ưu anten, quét tham số, tối ưu lọc và chạy dự án đang mở.

- API cùng phiên gửi thiết lập Solver.HardwareAcceleration và MaximumNumberOfGPUs vào History rồi gọi run_solver trên project đang mở. Cấu hình được lưu cùng dự án. Thử trước với bản sao. Nếu CST từ chối, đọc History/Messages và thử Batch ở lượt khác. UAD không tự thử lại. Lệnh API trực tiếp có thể khiến giao diện UAD bận đến khi CST trả về. Các vòng tối ưu chạy trong worker riêng.
- Mỗi worker vẫn tạo riêng một môi trường CST và tái sử dụng trong cả vòng lặp. Nếu đã mở CST ngoài worker, cửa sổ đó vẫn tồn tại. Mỗi lượt tiếp tục lưu một file .cst riêng. Khi chạy tối ưu từ đầu, không cần bấm Connect CST trước.
- Batch vẫn là mặc định để tương thích. Sau khi lưu và đóng project, UAD chỉ yêu cầu đóng phiên trống khi xác minh PID mới do chính kết nối tạo và đọc được danh sách project trống. Nếu không xác minh được hoặc còn project, UAD giữ phiên và có thể vẫn thấy hai cửa sổ. Nếu đã yêu cầu đóng nhưng không xác nhận được phiên thoát, UAD dừng trước khi chạy batch. Không cưỡng bức kết thúc tiến trình. Có thể cần Connect CST lại sau batch trực tiếp. Hàng đợi file có sẵn vẫn dùng batch. CST có thể hiển thị thông báo frontend trong chế độ này.
- Chế độ API cần kiểm chứng trên bản CST và giấy phép thực tế. Không có thao tác tự bấm Retrieve License, thay đổi giấy phép hay cho phép phần cứng chưa được xác minh.

## Tối ưu mô phỏng

1. Với anten, thử thiết kế nhỏ cùng mesh, band và monitor. So sánh S11, gain và thời gian với cùng thiết kế chạy batch. API cùng phiên bỏ bước khởi chạy batch và mở lại project để đọc farfield.
2. Với bộ lọc, bắt đầu 1 lượt. Chỉ kích thích port 1 được bật mặc định cho thiết lập tối ưu mới vì hàm mục tiêu dùng S11 và S21. Cả hai port vẫn có trong mô hình. Bỏ chọn khi cần S12/S22 hoặc khi xác minh đầy đủ thiết kế cuối. Job cũ thiếu tùy chọn này giữ kích thích mặc định của CST. UAD bỏ qua macro hình học trùng hoàn toàn trong một vòng tìm kiếm, không tái sử dụng kết quả cũ. Giới hạn phút bằng 0 là không giới hạn. Hết thời gian thì dừng trước lượt mới.
3. Xem performance.json trong từng run_*/case_* do worker thực hiện. elapsed_s đo lượt đánh giá, phases_s tách dựng mô hình, mesh, solver, đọc kết quả và đóng file. Các bước batch có thêm thời gian bàn giao và mở lại khi cần. Đây là thời gian thực tế do UAD quan sát, có thể gồm khởi động, lưu và chờ API. So sánh tổng thời gian của nhiều lượt có cùng thiết lập, kiểm tra hội tụ và sai lệch S-parameters. File *.gpu.jsonl chỉ ghi yêu cầu GPU, trạng thái và lỗi. gpu_verified=false cho tới khi người dùng đối chiếu solver log.
4. Tính số CuPy cho mảng anten và Monte Carlo bộ lọc chia lô theo VRAM trống ước tính. Monte Carlo chỉ tính S21 trong bước dung sai, giữ đầy đủ lượt mẫu cho từng tần số. Không đảm bảo tránh mọi lỗi hết VRAM. Cài CuPy tùy chọn theo ../gpu160/README.md. Thiết lập CuPy độc lập với CST.

## Kiểm thử

Linux, Python 3.12, Qt offscreen. Nhóm hồi quy 310 bài gồm 15 bài mới, 309 đạt và 1 bỏ qua do thiếu CUDA. Sau khi sửa nút đóng trùng tên QDialog.done, chạy lại tests.test_gpu162 với 16 bài, toàn bộ đạt. Hai nhóm có trùng bài. Không chạy toàn bộ các module ngoài nhóm này. Kiểm tra CST bằng đối tượng mô phỏng API và kiểm tra chia lô bằng NumPy. Chưa kiểm chứng Windows, CST 2024, RTX 4050 Laptop hoặc hiệu năng CUDA thật.

## Tham khảo

- [CST GPU Computing Guide 2024, mục 5](https://updates.cst.com/downloads/GPU_Computing_Guide_2024.pdf)
- [Ví dụ VBA thiết lập Solver GPU, phụ lục A.1](https://iris.uniroma1.it/retrieve/64002536-f891-435a-b844-8e3241cca96c/Tesi_dottorato_Baldazzi.pdf#page=91)
- [Ví dụ CST Python về kích thích port 1, mục 5.1](https://laserphotonics.uk/wp-content/uploads/2021/12/Scripting_the_CST_Studio_Suite_with_the_Python.pdf#page=7)
