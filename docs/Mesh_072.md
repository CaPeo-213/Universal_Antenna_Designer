# UAD 0.7.2 • Mesh cells và thời gian tối ưu

## Chạy thử trên CST 2024

1. Vào **Thiết kế → Auto Design…**. Tính anten, chọn phương án hợp lệ rồi bấm **Optimize in CST…**.
2. Thử **Số lượt tối đa** bằng 1, **Ô / bước sóng** bằng 15, **Mesh cells tối đa** bằng 500000. Đây là ví dụ thử giao diện, không phải mức khuyến nghị chung cho mọi anten.
3. Bấm **Start Optimization**. Theo dõi các cột Mesh cells, Ô/λ và Giây/lượt. Kiểm tra kích thước lưới và kết quả trong run_001/antenna.cst. Đối chiếu với run_001/mesh.json trước khi chạy nhiều lượt.
4. Chọn số lượt và số phút theo nhu cầu. Ví dụ đặt 20 phút để chương trình không bắt đầu lượt tiếp theo sau mốc đó. Đồng hồ bắt đầu khi vào vòng tối ưu, sau bước kết nối CST. Bao gồm tạo mô hình, chia lưới, chạy solver và đọc kết quả. Lượt đang chạy vẫn hoàn tất nên tổng thời gian có thể vượt mốc. Nhập 0 để bỏ giới hạn phút.

## Cách chọn lưới

| Ô / bước sóng | Mesh cells tối đa | Hành vi |
|---|---|---|
| Tự động | Không giới hạn | Giữ nguyên luồng CST cũ, không gọi macro đếm ô. Hai cột lưới hiện dấu gạch ngang. |
| 6–100 | Không giới hạn | Áp dụng mật độ nhập cho lưới Hex gần và xa, kiểm tra và ghi tổng ô. |
| Tự động | Số nguyên dương | Thử từ 20 ô/λ rồi giảm nếu vượt giới hạn. |
| 6–100 | Số nguyên dương | Thử từ số ô/λ đã chọn rồi giảm nếu cần. |

Giới hạn là số ô của lưới ban đầu trước solver. Không bảo đảm đúng số ô mong muốn, mức RAM, số ô sau khi solver tinh chỉnh hoặc thời gian mỗi lượt. CST vẫn cần tạo lưới thử ban đầu, có thể tốn bộ nhớ trước khi UAD kiểm tra giới hạn. Với mô hình lớn, bắt đầu ở mật độ thấp và kiểm tra trên một lượt.

Mỗi biến thể bắt đầu lại từ mật độ đã chọn. Bộ điều khiển dùng MeshSettings với StepsPerWaveNear và StepsPerWaveFar, sau đó Mesh.Update và Mesh.GetNumberOfMeshCells. Nếu vượt trần, giảm mật độ dựa trên căn bậc ba của tỷ lệ số ô rồi đo lại. Dừng trước solver nếu vẫn vượt trần ở 6 ô/λ, không đọc được số ô hoặc CST từ chối lệnh. Mốc 6 là giới hạn tìm kiếm của UAD, không đảm bảo độ chính xác. Kiểm tra lỗi trong error.json, worker.log và cells_*.bas. Các lệnh VBA cần kiểm tra trên bản CST cài tại máy.

Để so sánh ứng viên ổn định hơn, cố định số ô/λ và bỏ giới hạn tổng nếu tài nguyên cho phép. Lưới thô có thể làm sai vị trí cộng hưởng và gain, đặc biệt ở khe cấp và lớp kim loại mỏng. Mở best_design.json trong Simulation Setup để kiểm tra lại thiết kế tốt nhất với lưới mịn hơn chỉnh trong CST. Đối chiếu S11, VSWR, gain và tần số cộng hưởng giữa các mức lưới. Các tùy chọn ở đây chỉ áp dụng cho Optimize in CST.

## Nhật ký và kiểm thử

job.json lưu cells_per_wave, max_cells và minutes. history.csv và metrics.json lưu mật độ đã yêu cầu ở lần chia lưới được chấp nhận, tổng ô CST báo và thời gian lượt. mesh.json lưu từng lần thử lưới khi bật điều khiển. summary.json ghi trạng thái time khi dừng vì hết thời gian. Kết quả tốt nhất đã lưu trước lỗi vẫn nằm trong thư mục phiên.

Chạy `python -m unittest tests.test_mesh_budget -v` từ thư mục chứa main.py. Kiểm thử sử dụng API giả lập và dữ liệu tổng hợp.
