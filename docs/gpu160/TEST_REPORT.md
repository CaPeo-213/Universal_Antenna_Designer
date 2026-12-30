# UAD v1.6.0 — Kết quả kiểm thử

Môi trường: Linux x64, Python 3.12.16, NumPy 1.26.4, SciPy 1.13.1, PySide6 6.6.3, Shapely 2.0.7; Qt offscreen. Các thư viện được cài theo requirements.txt. Môi trường không có CST 2024, CUDA hoặc GPU NVIDIA; không kiểm thử solver vật lý hoặc đo tốc độ GPU thực tế.

| Bộ kiểm thử | PASS | Skip | Fail/Error |
|---|---:|---:|---:|
| Hồi quy nhóm mô phỏng/RF/CST (9 module) | 242 | 0 | 0 |
| unittest discover -s tests -v | 910 | 1 | 0 |
| tests.test_gpu160 (lần chạy cuối, 11 bài) | 10 | 1 | 0 |

Bộ toàn hệ thống bắt đầu trước khi thêm 2 bài kiểm tra UI lưu cấu hình và tương đương Monte Carlo. Hai bài bổ sung cùng các bài GPU được chạy lại trong bộ tests.test_gpu160 cuối (10 PASS, một skip). Bài skip là so sánh CPU với CUDA vật lý, do không có CuPy/GPU trong môi trường này. Các bài GPU giả lập xác minh dispatch và luồng CST process, không xác nhận CUDA hay CST vật lý.

Đối chiếu Monte Carlo 300 lượt theo lô vs chạy tuần tự, cùng seed 151: sai lệch tối đa 0.0 dB trong bài thử CPU. Lỗi GPU batch mô phỏng trả mã 4 không chạy lại API CPU và không đọc kết quả giả. Kiểm tra giao diện xác nhận solver controls truyền đúng GPU count từ cấu hình chung sang filter tuner. Compileall: PASS.

Toàn bộ các demo và file gốc từ v1.5.4 được giữ; không đổi định dạng JSON thiết kế. Bản phát hành bổ sung kiểm tra dữ liệu, core backend, GPU batch chung và hướng dẫn mới; không tuyên bố mọi công đoạn được offload GPU.

## Nghiệm thu bắt buộc trên máy Windows/CST thật
1. Cài v1.6.0 vào thư mục riêng, chạy bộ test.
2. Cài CUDA + CuPy, chạy tools.check_gpu và test_gpu160 để bỏ trạng thái skip.
3. Thử CST GPU trên một thiết kế nhỏ đã có kết quả CPU; đọc solver log, kiểm tra hội tụ, S11 và S21.
4. Với GPU RTX 4050 Laptop chưa được CST xác minh, đọc README mục 4; không coi exit code 0 là bằng chứng GPU đã chạy.
5. So sánh thời gian chạy và độ lệch đáp ứng với CPU ở cùng cấu hình mesh, port, band và solver.
