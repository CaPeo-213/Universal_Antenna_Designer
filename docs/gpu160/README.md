# UAD v1.6.0 — Core & GPU Upgrade

Nâng cấp từ mã nguồn v1.5.4. Không thay đổi công thức thiết kế, mã định danh mẫu, định dạng JSON/s2p và macro hình học cũ. Mục tiêu của bản phát hành là chuẩn hóa đường chạy mô phỏng và mở rộng tăng tốc GPU đến các mạch lọc RF.

## 1. Hai backend độc lập

| Chức năng | Backend GPU | Ghi chú |
|---|---|---|
| Anten đơn, fractal, PDF/CAD tương thích, thiết lập mô phỏng | CST Time Domain GPU batch | Chọn GPU trong Thiết lập mô phỏng |
| Tối ưu anten và quét tham số | CST Time Domain GPU batch | Mỗi ca độc lập; cùng cấu hình GPU và mesh |
| Mảng anten: array factor 2D/3D | CuPy/CUDA | Mô hình AF, không phải full-wave |
| Mảng anten: full-wave | CST Time Domain GPU batch | Tạo dự án, rà soát cổng/trọng số/solver, chạy GPU dự án đang mở |
| Bộ lọc LC lý tưởng | CuPy/CUDA | Đáp ứng ABCD, S11/S21/S22 |
| Bộ lọc linh kiện thực, Q/ESR/SRF | CuPy/CUDA | Đáp ứng ABCD; phân tích dung sai Monte Carlo theo lô |
| Mạch RLC tương đương | CuPy/CUDA | Đáp ứng tần số |
| Phối hợp trở kháng | CuPy/CUDA | Quét biến đổi trở kháng |
| Vi dải có mô hình đường truyền | CuPy/CUDA | Ước lượng đáp ứng, không thay thế EM |
| Vi dải: Hairpin, Interdigital, Parallel Coupled, Stepped Impedance, các stub | CST Time Domain GPU batch | Tối ưu S11/S21 theo dữ liệu solver thật |

Thiết kế hình học, tổng hợp linh kiện bằng công thức vô hướng, DFM, lập lưới, I/O, hiển thị, xử lý kết quả, chọn bước tối ưu và các công đoạn CST không hỗ trợ GPU vẫn chạy trên CPU. Với cấu trúc ghép cộng hưởng chưa có mô hình đường truyền, phần mềm không tạo đường S-parameter giả. Phải mô phỏng CST.

## 2. Cài mới trên Windows 11 / Python 3.9

Giữ bản 1.5.4 làm dự phòng. Giải nén vào thư mục mới, ví dụ D:\UAD_v1.6.0. Mở PowerShell ở nơi có main.py:

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m tools.check_environment
.\.venv\Scripts\python.exe -m unittest tests.test_gpu160 -v
.\.venv\Scripts\python.exe main.py
```

Cập nhật đường dẫn CST/API của bạn trong config/cst_config.yaml. Có thể sao chép các thiết kế, dự án, cơ sở dữ liệu cá nhân và các thiết lập cần thiết từ bản cũ sau khi sao lưu. Không chép đè toàn bộ thư mục code cũ vào bản mới.

### Bật CUDA cho tính toán nội bộ (không bắt buộc)

- Dùng driver NVIDIA tương thích với CUDA Toolkit 12.x.
- Cài CUDA Toolkit 12.x phù hợp CuPy 13.4 (ví dụ 12.6) trước.
- Cấu hình Python 3.9 x64, cài CuPy đúng một biến thể. Nếu đã cài cupy/cupy-cuda11x, gỡ biến thể xung đột trước.
- GPU của laptop bạn có 6 GB VRAM. Việc sử dụng CUDA là độc lập với phần hỗ trợ GPU của CST.

```powershell
nvidia-smi
.\.venv\Scripts\python.exe -m pip install -r requirements-gpu.txt
.\.venv\Scripts\python.exe -m tools.check_gpu --device 0
.\.venv\Scripts\python.exe -m unittest tests.test_gpu160 -v
```

Kiểm tra GPU sẽ thực hiện phép toán CUDA, đồng bộ, đọc tên GPU và VRAM; sau đó CLI đối chiếu đáp ứng LC CPU/GPU. Lần đầu có thể chậm do khởi tạo kernel. Không có CUDA thì UAD vẫn chạy CPU.

## 3. Thiết lập toàn hệ thống

Mở **Tính toán / GPU → Cấu hình GPU toàn hệ thống…** (hoặc tab CST → Cấu hình GPU).

- **CPU • NumPy**: mặc định để đảm bảo môi trường cũ vẫn mở được.
- **Tự động**: thử CUDA; nếu preflight không khả dụng, dùng CPU và hiện lý do ở tooltip. Không tự động chạy lại một phép tính bị lỗi CUDA sau khi kernel đã bắt đầu.
- **Chỉ GPU**: yêu cầu CUDA hoạt động; nếu không khả dụng, cảnh báo hoặc báo lỗi thay vì giả vờ dùng GPU.
- Chỉ số CUDA: 0 cho GPU đầu tiên. UAD tính số trên một GPU.
- **Yêu cầu GPU cho CST Time Domain**: bật riêng, Số GPU CST = 1 cho laptop của bạn. Không yêu cầu CuPy.
- Nhấn **Kiểm tra CUDA bằng phép tính thực**, rồi OK. Thiết lập lưu trong .uad.ini tại thư mục dự án. Backend hiển thị lần tính gần nhất, không phải mức sử dụng GPU theo thời gian thực.

## 4. CST 2024 và RTX 4050 Laptop

Theo GPU Computing Guide 2024 mục 5.2, dòng lệnh batch cho solver transient hỗ trợ tham số -withgpu. Cần license đủ token và thiết lập solver thích hợp. RTX 4050 Laptop không có trong danh sách card được xác minh của tài liệu này.

**Không tự động bật phần cứng chưa được xác minh.** Tài liệu mục 8 mô tả cách thử trên GPU chưa được xác minh nếu chạy được mã CUDA 11.8 và có ít nhất 4 GB VRAM trống. CST không khuyến nghị và không bảo đảm hỗ trợ hoặc độ chính xác trên phần cứng đó. Chỉ thử trên bản sao dự án nhỏ, kiểm tra kết quả CPU đối chiếu và không dùng trực tiếp kết quả chưa kiểm chứng cho quyết định kỹ thuật.

Nếu hiểu rủi ro và muốn thử chính thức tùy chọn này, mở PowerShell mới rồi đặt biến chỉ trong phiên đó trước khi mở UAD. Không cần thay đổi Registry hoặc cấu hình hệ thống:

```powershell
$env:CST_HWACC_ALLOW_UNVERIFIED_HARDWARE = "1"
.\.venv\Scripts\python.exe main.py
```

Đóng UAD và PowerShell để bỏ thiết lập, hoặc xóa biến trong phiên hiện tại với `Remove-Item Env:CST_HWACC_ALLOW_UNVERIFIED_HARDWARE`. Không chạy đồng thời nhiều mô phỏng GPU trên laptop 6 GB. Giá trị GPU được chọn chỉ là yêu cầu; log solver và kết quả là bằng chứng cuối cùng.

Nguồn:
- [Dassault Systèmes CST Studio Suite GPU Computing Guide 2024](https://updates.cst.com/downloads/GPU_Computing_Guide_2024.pdf), mục 2, 4, 5.2 và 8.
- [CuPy 13.4 Installation](https://docs.cupy.dev/en/v13.4.0/install.html).

## 5. Kiểm tra một lượt bộ lọc vi dải

1. Thiết kế → Bộ lọc RF → Vi dải.
2. Mở assets/demo/microstrip152/Hairpin/microstrip.json.
3. Nhấn Tối ưu CST • S11 / S21.
4. Kiểm tra DFM, chọn một lượt, bật GPU, số GPU 1. Các trường mesh giống phần thiết lập anten.
5. Chạy và chọn thư mục lưu. Mỗi lượt tạo filter.cst; GPU path lưu/đóng project, chạy batch và đợi kết thúc, rồi đọc hai trace thật.
6. Xem filter.gpu.jsonl, worker.log, S11.csv, S21.csv, score.json. Log GPU chứa argv và returncode; gpu_verified=false nghĩa là chưa đối chiếu solver log. Nếu không đọc được S-parameters hoặc CST trả lỗi, UAD báo lỗi, không thay bằng kết quả mô phỏng giả.
7. Mở lại file .cst sau khi kết thúc. Kiểm tra CST Messages/solver log và kết quả hội tụ. So sánh với một lượt CPU ở cùng mesh.

Với mảng/CAD đã được tạo trong CST, mở hoặc giữ dự án đã lưu, chuẩn bị Time Domain và kiểm tra toàn bộ các cổng. Dùng **Tính toán / GPU → Chạy GPU dự án CST đang mở…**. Không chuyển kiểu solver tự động và không tự áp trọng số mảng. Chỉ đóng hộp thoại sau khi tiến trình kết thúc.

## 6. Core Engine

- Hợp đồng dữ liệu/history trước khi tạo project: kiểm tra object JSON, NaN/Inf, cấu trúc và nội dung history. Các kiểm tra hình học chuyên biệt cũ vẫn được giữ.
- Run.adopt: tái sử dụng đường chạy solver chung cho dự án đã lưu.
- Batch.wait: giao diện chờ đồng nhất dành cho worker, ghi mã thoát và không tự chuyển CPU.
- Backend số dùng adapter NumPy/CuPy, trả NumPy về GUI/export để giữ định dạng.
- Dữ liệu thiết kế trước v1.6.0 được hỗ trợ; lọc job cũ không có mục solver sẽ dùng CST mặc định.
- Chưa triển khai CAD kernel mới, Undo/Redo toàn hệ thống hay HFSS, trong phạm vi phiên bản này.

## 7. Kiểm thử

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_gpu160 -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Bài test thật CUDA tự bỏ qua khi không có GPU; các test mock chỉ xác minh đường điều phối, không phải hiệu năng hay tính tương thích CST thật. Xem TEST_REPORT.md trong thư mục này cho kết quả môi trường phát triển.
