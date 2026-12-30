# UAD v0.5.2 • Fractal Patch và GPU

## Cài đặt trên v0.5.1

Đóng UAD, sao lưu mã nguồn. Giải nén ZIP vào thư mục tạm. Gộp nội dung UAD_v0.5.2_Update vào thư mục chứa main.py. Thay các tệp cùng tên. Nếu đã sửa config/app_config.yaml thì giữ tùy chỉnh và chỉ đổi version thành "0.5.2". Giữ nguyên .venv và config/cst_config.yaml.

```powershell
Set-Location D:\Universal_Antenna_Designer
.\.venv\Scripts\python.exe -m unittest tests.test_patch_gpu -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe main.py
```

## Thư viện

Nhấn Ctrl+L → Fractal Patch. Hai mẫu Cross-Slot cũ vẫn đứng đầu. Chọn một trong sáu mẫu bên dưới rồi nhấn Open Designer. Mỗi mẫu có JSON trong assets/demo. Đổi Template sẽ nạp lại thông số mặc định, nên lưu thiết kế trước.

![Sáu mẫu bậc 2](UAD_Fractal_Patches_052.png)

| Mẫu | Cách tạo hình | Tệp mẫu |
|---|---|---|
| Sierpinski Carpet | Khoét ô trung tâm, lặp ở tám ô còn lại | demo_sierpinski_carpet.json |
| Vicsek Plus Slots | Năm cụm theo trục X và Y | demo_vicsek_plus.json |
| Vicsek X Slots | Năm cụm theo đường chéo | demo_vicsek_x.json |
| Cantor Bar Slots | Rãnh ngang chia nhánh, đối xứng qua trục feed | demo_cantor_slots.json |
| H-Tree Slots | Cụm chữ H lặp tại bốn đầu, có cầu kim loại giữa các cấp | demo_h_tree.json |
| Minkowski Edge | Các khuyết bậc thang trên ba cạnh, dành cạnh trái cho feed | demo_edge_minkowski.json |

![Designer](Patch_052.png)

- Fractal order chọn 1–3. Bậc 3 Vicsek có 125 lỗ và một rãnh feed, nên thử bậc 1 trước để kiểm tra Boolean và lưới.
- Pattern / side là tỉ lệ vùng tạo họa tiết so với cạnh patch. Mặc định 0,74. Để giữ mối nối với inset, phần mềm yêu cầu khoảng dự phòng trên 0,02 mm. Đây là điều kiện hình học, cần kiểm tra lại theo công nghệ gia công.
- Dùng chung bo 125 × 100 mm, patch 84 × 84 mm, FR4 1,6 mm, đồng 0,035 mm, ground đầy đủ. Feed rộng 3 mm, sâu 6 mm tính từ cạnh patch. Chấm đỏ chỉ vị trí port. Target 0,9 GHz và 50 Ω là giá trị thử. Kích thước nhập tay, chưa hiệu chỉnh cộng hưởng hoặc phối hợp. Các mẫu là biến thể UAD, không kế thừa kết quả đo từ bài báo.
- Save Design JSON rồi dùng Simulation Setup để tạo hình học và port trong dự án mới. Nút Generate Geometry chỉ dựng hình. Không cần thực hiện cả hai bước dựng hình.

## Simulation Setup và GPU

![Simulation Setup](GPU_052.png)

1. Kiểm tra model GPU, driver và quyền dùng GPU trong giấy phép theo hướng dẫn CST 2024 bên dưới. Có thể đối chiếu trong CST ở Setup Solver → Acceleration. UAD không tự dò GPU hay token khả dụng.
2. Connect CST → Thiết kế → Thiết lập mô phỏng → Open Design JSON. Đặt dải tần, trở kháng, monitor. Tính năng GPU áp dụng cho các mẫu dùng HF Time Domain hiện có.
3. Bỏ chọn Hardware acceleration để dùng run_solver qua API theo thiết lập CST hiện tại. Chế độ này không ép tắt GPU. Muốn chạy đối chứng CPU, tắt Hardware acceleration trong CST trước khi chạy qua API.
4. Để yêu cầu GPU, chọn Hardware acceleration (GPU) và đặt Devices bằng 1 khi thử lần đầu. Con số là số thiết bị cần dùng, không phải mã GPU. Giới hạn giao diện là 16. Số có thể sử dụng phụ thuộc máy và giấy phép.
5. Nhấn Create NEW CST project and apply setup. Dùng tên mới. Kiểm tra History List, lưới, cổng và monitor trong CST. Đánh dấu đã kiểm tra rồi chọn Run GPU Batch. Hộp xác nhận cho phép hủy trước khi lưu và đóng project. Không đổi project khi đang thao tác.
6. UAD lưu và đóng riêng project vừa chuẩn bị rồi chạy file thực thi từ cst_install_dir trong config/cst_config.yaml. Ví dụ lệnh tương đương trong PowerShell cho solver transient trên Windows như sau.

```powershell
& "C:\Program Files (x86)\CST Studio Suite 2024\CST Design Environment.exe" -m -r -withgpu=1 "D:\Universal_Antenna_Designer\projects\example.cst"
```

7. Không chạy thêm lệnh trên nếu đã nhấn Run GPU Batch. Để cửa sổ Setup mở nếu muốn xem trạng thái tiến trình. Đóng cửa sổ không hủy tác vụ và sẽ ngừng theo dõi khi cửa sổ bị giải phóng. Tệp .gpu.jsonl bên cạnh .cst ghi yêu cầu, PID và trạng thái tiến trình khi quan sát được. PID hoặc exit code 0 không xác nhận dùng GPU hay hội tụ. Kiểm tra CST Messages, nhật ký solver và S11. Chỉ mở lại bằng CST → Open Project khi xác nhận CST đã chạy xong.
8. Nếu báo lỗi, kiểm tra đường dẫn EXE, project có bị khóa, GPU, driver, token và loại solver. UAD không tự chạy lại bằng CPU. Để thử lại, dùng tên project mới. Kết quả GPU không tự mở trong Result Viewer như luồng API.

## Nguồn kỹ thuật

- [CST Studio Suite 2024 GPU Computing Guide](https://updates.cst.com/downloads/GPU_Computing_Guide_2024.pdf), mục 2, 4, 5.1, 5.2 và bảng phần cứng.
- [Sierpinski Carpet](https://www.sciencedirect.com/science/article/pii/S2772671123002152)
- [Vicsek slots](https://www.mdpi.com/2076-3417/12/3/1142)
- [Cantor fractal slots](https://www.cambridge.org/core/journals/international-journal-of-microwave-and-wireless-technologies/article/abs/broadband-microstrip-antennas-with-cantor-set-fractal-slots-for-vehicular-communications/39F8F7C1EF6C90D7ACD955600234D880)
- [H-Tree slots](https://doi.org/10.1080/09205071.2019.1618740)
- [Minkowski Island](https://www.mdpi.com/2076-3417/8/3/334)
