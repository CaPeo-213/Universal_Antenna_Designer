# UAD v1.6.1 — Báo cáo kiểm thử

Môi trường kiểm thử: Linux x64, Python 3.12.16, Qt/PySide6 6.6.3 offscreen, NumPy 1.26.4, SciPy 1.13.1, psutil 7.2.2. Kiểm tra cú pháp Python 3.9 cho các file Python mới và sửa: PASS. Chưa chạy trên Windows 11/Python 3.9.13/CST Studio Suite 2024 hoặc GPU NVIDIA vật lý.

| Bộ kiểm thử | PASS | Skip | Fail/Error |
|---|---:|---:|---:|
| Hồi quy toàn bộ 913 bài có sẵn trong v1.6.0 | 912 | 1 | 0 |
| tests.test_resource161 (bản cuối, 25 bài mới) | 25 | 0 | 0 |
| Tổng hai nhóm không trùng nhau | 937 | 1 | 0 |

Lệnh hồi quy được bắt đầu trước khi tạo test_resource161.py; nhóm mới được chạy riêng ở bản cuối. Hồi quy 205.086 s; bài mới 1.333 s. Một bài skip là test_real_cuda của v1.6.0, vì môi trường không có CuPy/CUDA. Không có lỗi unittest.

Các phép thử mới xác minh:
- Phân tích CSV nvidia-smi, xử lý giá trị N/A, nhiều card, thiết bị không khả dụng.
- Kiểm tra ngưỡng RAM/VRAM, thiếu mẫu/stale, cảnh báo nhiệt, công thức kịch bản mesh, đọc mesh.json.
- SQLite telemetry, trạng thái bị gián đoạn, không tự xác nhận GPU, không ghi thời gian giả khi khôi phục.
- Queue tuần tự, không launch nếu guard chưa đạt, xử lý lỗi, hủy/sắp xếp lượt chờ, xác minh file đã thay đổi, hardlink, khôi phục sau gián đoạn.
- So sánh thời gian cặp dự án byte-identical; sử dụng tiến trình stub bằng Python để kiểm tra Popen, log và mã thoát thật (không phải CST).
- Benchmark LC CPU-only và nhánh CUDA với backend giả lập NumPy để kiểm tra luồng so sánh; không dùng tỉ số giả lập để đánh giá GPU thật.
- Kiểm tra Qt Resource Monitor 5 tab, mẫu GPU giả lập, khóa queue, đóng hộp thoại an toàn.
- Smoke test bổ sung: GUI benchmark chạy QProcess thật và tạo báo cáo CPU-only; CLI monitor lấy mẫu CPU/RAM thật và trả GPU unavailable. Đã mở và quan sát cả năm tab Qt offscreen.
- Compileall: PASS.
- Bảo toàn 921 file có sẵn trong gói v1.6.0 (có cập nhật các module đã nêu); không bỏ demo cũ.

Benchmark CLI 100001 điểm, 7 lần lặp: CPU median khoảng 0.0125 s trong một lần thử máy phát triển; GPU không khả dụng, không có tỉ số tốc độ. Không dùng số này để dự báo RTX 4050 hoặc CST.

## Nghiệm thu thực tế trên máy người dùng

1. Cài đặt v1.6.1 với Python 3.9.13 x64, cấu hình đường dẫn CST, chạy unittest.
2. Chạy nvidia-smi, tools.check_gpu, tools.benchmark_compute, tests.test_gpu160. Kiểm tra GPU thật và VRAM.
3. Mở Resource Monitor, chạy benchmark LC, kiểm tra sai số; nếu không có CUDA, xác nhận trạng thái CPU-only.
4. Chuẩn bị các bản sao độc lập của dự án anten và bộ lọc vi dải nhỏ, HF Time Domain đã thiết lập; lập queue và kiểm tra RAM/VRAM, PID, mã thoát, log và lịch sử.
5. Mở lại CST để đối chiếu hội tụ, S11/S21/farfield, điều kiện mesh và solver log. Cần thực hiện trên máy CST thật trước khi đánh giá khả năng chạy bằng RTX 4050 Laptop 6 GB. Card chưa được CST 2024 xác minh theo hướng dẫn v1.6.0. Không dùng kết quả chưa kiểm chứng cho quyết định kỹ thuật.
