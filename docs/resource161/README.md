# UAD v1.6.1 — Compute Resource Monitor

Bản nâng cấp từ v1.6.0. Giữ nguyên kiến trúc GPU nội bộ (CuPy) và đường chạy GPU CST Time Domain; bổ sung theo dõi tài nguyên, quản lý lượt chạy và đo thời gian thực tế. Không thay solver CST.

## 1. Cài đặt

Giải nén ZIP vào thư mục mới (ví dụ `D:\UAD_v1.6.1`), giữ bản cũ để dự phòng. Vào thư mục chứa main.py. Python 3.9.13 x64, PowerShell:

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_resource161 -v
.\.venv\Scripts\python.exe main.py
```

Chỉnh đường dẫn CST trong config/cst_config.yaml. psutil được bổ sung vào requirements.txt để lấy thông tin CPU, RAM và tiến trình. GPU monitor đọc nvidia-smi thông qua driver NVIDIA, không yêu cầu CuPy.

Cài và kiểm tra CuPy riêng khi cần tính toán LC/RLC, mảng anten, matching và đường truyền trên GPU. Xem [hướng dẫn v1.6.0](../gpu160/README.md), bao gồm lưu ý phần cứng chưa xác minh trên CST 2024 (RTX 4050 Laptop). Số GPU CST và CUDA device là hai thiết lập khác nhau.

```powershell
nvidia-smi
.\.venv\Scripts\python.exe -m pip install -r requirements-gpu.txt
.\.venv\Scripts\python.exe -m tools.check_gpu --device 0
```

Chỉ cài requirements-gpu sau khi chuẩn bị toolkit/driver tương thích như hướng dẫn v1.6.0. Không cần cài CuPy chỉ để dùng Resource Monitor. Bản này không tự cho phép GPU chưa được CST xác minh và không tự đổi kiểu solver.

## 2. Giám sát tài nguyên

Mở **Tính toán / GPU → Giám sát tài nguyên / Hàng đợi CST…**.

- **Tổng quan**: % CPU, RAM, % GPU, VRAM, nhiệt độ nếu đọc được. Biểu đồ 60 mẫu gần nhất, bảng từng card, mặc định lấy mẫu khoảng 2 giây/lần (có thể lâu hơn nếu lệnh driver bị chậm).
- **Tiến trình CST**: PID, tên, RAM RSS, trạng thái hệ điều hành của tiến trình CST/UAD worker nhận dạng được. Không phải danh sách đầy đủ tất cả tác vụ GPU; không tự kết thúc tiến trình.
- **Hàng đợi CST**: lập danh sách dự án anten, mảng, fractal hoặc bộ lọc vi dải có solver Time Domain đã cấu hình; điều phối từng lượt.
- **Ước lượng mesh**: nhập số mesh cells hoặc đọc mesh.json được UAD chấp nhận; thay đổi giả định byte/cell và overhead để thử kịch bản RAM/VRAM.
- **Benchmark / lịch sử**: LC-ABCD CPU/CUDA và cặp chạy CST; xem/cập nhật lịch sử các lượt solver qua đường UAD đã tích hợp.

Mức nhiệt và bộ nhớ không đọc được hiển thị N/A, không phải 0. Theo dõi GPU toàn card, không suy ra GPU từng tiến trình. Tính năng không giới hạn công suất hoặc điều chỉnh tốc độ quạt.

Hộp thoại là modal để tránh khởi chạy chồng chéo với các cửa sổ mô phỏng CST khác của cùng UAD. Khi đang tối ưu bộ lọc, quét tham số hoặc tối ưu anten ở hộp thoại cũ, có thể giữ một PowerShell khác ở thư mục source để theo dõi tài nguyên toàn máy cùng lúc:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m tools.monitor_resources
# Ctrl+C để dừng; không dừng CST
.\.venv\Scripts\python.exe -X utf8 -m tools.monitor_resources --samples 10 --jsonl
```

## 3. Cách dùng hàng đợi CST

1. Tạo hoặc lưu thiết kế anten/bộ lọc trong CST, cấu hình HF Time Domain, port, mesh, monitors. Kiểm tra license và thiết kế đúng trước khi chạy. Lưu và đóng từng dự án, không để CST bên ngoài đang sử dụng các file đó.
2. Tạo bản sao các dự án cần chạy; hàng đợi sẽ ghi kết quả trực tiếp vào bản sao đã chọn. Không dùng bản gốc quan trọng.
3. Chọn **CST mặc định • không yêu cầu GPU** hoặc **CST Time Domain • yêu cầu GPU**; với RTX 4050 Laptop chọn 1 GPU, không chạy nhiều solver đồng thời.
4. Bấm **Thêm .cst…**. Có thể chọn nhiều file. Dự án trùng hoặc hardlink đang chờ, chạy hoặc chưa xác nhận sau gián đoạn sẽ bị từ chối.
5. Mặc định bật kiểm tra RAM trống ≥ 2 GiB và VRAM trống ≥ 4 GiB/card trước lượt mới. Đây là các ngưỡng lập kế hoạch tùy chỉnh, không phải yêu cầu đảm bảo cho mọi thiết kế. Dữ liệu cũ hoặc không đọc được sẽ giữ lượt chờ. Chỉ tắt guard khi đã tự kiểm tra tài nguyên.
6. Bấm **Bắt đầu / tiếp tục**, đọc và xác nhận điều kiện. UAD chạy tuần tự một lượt tại một thời điểm; nếu file bị thay đổi từ lúc lập queue hoặc tiến trình báo lỗi, queue tạm dừng.
7. **Tạm dừng sau lượt này** giữ các lượt chưa chạy. **Hủy lượt chờ** không kết thúc solver đang chạy. Sửa thứ tự sau khi tạm dừng. Không đóng hộp thoại trong lúc đang sở hữu một tiến trình; chờ đến khi tiến trình kết thúc.
8. Nếu phiên UAD bị tắt đột ngột, lượt chạy cũ ghi trạng thái chưa xác nhận. Kiểm tra Task Manager, CST, file kết quả và log; xác nhận thủ công để cho phép tiếp tục. Không tự chạy lại. PID cũ vẫn tồn tại thì không xác nhận được. UAD không tự kill CST.
9. Mã thoát 0 chỉ nghĩa là tiến trình trả về bình thường. Mở dự án trong CST sau khi hoàn tất, kiểm tra Messages/solver log, hội tụ, S-parameters và farfield. CST mặc định có thể tự dùng GPU nếu cấu hình CST bật GPU; nhãn này không khẳng định CPU. GPU yêu cầu chỉ là tham số batch.

Hàng đợi hiện điều phối các .cst đã được thiết lập sẵn, không tự tạo geometry/port, đổi mesh/solver, thay thế các vòng tối ưu tham số hoặc dùng CST Frequency Domain với tham số GPU Time Domain. Khóa QLockFile ngăn hai Resource Monitor cùng điều phối một thư mục UAD, không ngăn CST hoặc UAD khác chạy ngoài queue. UAD theo dõi tiến trình batch được khởi chạy, không xác nhận các tiến trình solver đã tách khỏi launcher; kiểm tra CST nếu có bất thường. Người dùng cần chủ động đảm bảo không chạy chồng chéo.

## 4. Benchmark

### LC-ABCD

Chọn số điểm tần số, số lần lặp, CUDA device và nhấn **Benchmark LC CPU/CUDA**. Workload cố định lọc BP LC bậc 5, 2400–2485 MHz, tính trên dải 2000–3000 MHz. So sánh median thời gian sau warm-up; bao gồm truyền dữ liệu NumPy/CuPy và đồng bộ GPU. Chỉ xuất tỉ số CPU/GPU khi backend xác nhận CUDA và sai số tuyệt đối lớn nhất ≤ 1e-7; giá trị CPU-only khi CUDA không khả dụng. GPU có thể chậm hơn CPU với tác vụ nhỏ.

```powershell
.\.venv\Scripts\python.exe -X utf8 -m tools.benchmark_compute --points 100001 --repeats 7 --device 0
```

### CST

Tạo hai **bản sao độc lập, giống hệt byte** từ cùng một project .cst đã chuẩn bị (không dùng hardlink), tắt hardware acceleration trong cấu hình mặc định trước khi sao chép, giữ solver/ports/mesh giống nhau. Bấm **Thêm cặp so sánh…** và lần lượt chọn bản mặc định rồi bản GPU. Hàng đợi ghi thời gian wall-clock từ khởi chạy tới lúc UAD phát hiện tiến trình đã thoát; có cả startup và độ trễ poll. Chỉ hiện tỉ số khi cả hai lượt trả mã 0. Đối chiếu kết quả và solver log để biết phần cứng thực tế. Các khác biệt cache, file phụ, license, nhiệt độ hoặc hệ thống có thể ảnh hưởng; đây không phải đo thời gian riêng kernel hoặc chứng nhận tăng tốc.

## 5. Ước lượng mesh

`Memory (GiB) = cells × giả định bytes/cell / 2^30 + overhead (GiB)`.

Mặc định 96–256 bytes/cell, overhead 0.5 GiB, là **giả định minh họa tùy chỉnh**, không phải số đo hay công thức CST. Không cộng VRAM nhiều card như bộ nhớ liền mạch, không xác nhận dự án vừa VRAM từ kịch bản này. Cần dựa vào ước lượng CST và phép chạy thực tế. Không tự thay mesh/solver. Mục này chỉ hỗ trợ quyết định; không dùng để tự điều chỉnh ngưỡng queue.

## 6. Dữ liệu lưu ở đâu?

Trong thư mục default_project_dir (mặc định projects) có thư mục .uad_compute:

- queue.json: nhật ký trạng thái các lượt trong queue; chỉ tạm dừng khi mở lại.
- runs.sqlite3: lịch sử các lượt solver mới qua UAD (API mặc định, GPU batch, worker tối ưu/quét/bộ lọc khi gọi solver đã tích hợp); xem, làm mới và xuất CSV.
- [job-id].log: stdout/stderr của mỗi lượt hàng đợi, nếu CST xuất chúng; xem thêm log solver trong dự án.
- benchmark_*.json: kết quả benchmark LC, lưu cục bộ.
- Có thể xuất một mẫu CPU/RAM/GPU hiện tại dạng JSON từ giao diện.

GPU requested count là yêu cầu; gpu_verified không tự đặt thành true. Một dòng running cũ trong lịch sử có thể là phiên bị gián đoạn, không chứng minh PID còn chạy. Các job queue được xác nhận sau gián đoạn sẽ cập nhật dòng telemetry thành interrupted khi biết run ID; thời gian kết thúc không xác định. Dữ liệu trước v1.6.1 không được hồi tạo. Lịch sử CST lưu các lượt solver, không phải mọi phép tính hình học hay hàm số nội bộ; LC có báo cáo benchmark riêng.

## 7. Kiểm thử

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_resource161 -v
.\.venv\Scripts\python.exe -m unittest tests.test_gpu160 -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Xem TEST_REPORT.md. Trên máy phát triển không có CST và GPU/CUDA thật; thử nghiệm điều phối dùng mock và giao diện Qt offscreen. Cần smoke test trên Windows 11/CST 2024/RTX 4050 Laptop để kiểm tra khả năng thực tế của GPU.
