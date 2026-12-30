# UAD 0.7.1 • Automatic Antenna Optimization

## Trước lần chạy đầu tiên

Giải nén riêng, cài theo README.md. Chọn môi trường Python 64 bit có thể import cst.interface và cst.results của CST 2024. Kiểm tra hai đường dẫn trong config/cst_config.yaml. Bộ tối ưu mở DesignEnvironment trong tiến trình Python riêng, không dùng dự án đang mở trên Dashboard. Cần license solver và đủ dung lượng lưu từng dự án. Dùng đường dẫn ngắn nếu gặp lỗi đường dẫn trong CST.

1. Trong **Thiết kế → Auto Design…**, nhập tần số, băng thông, gain tối thiểu, S11 tối đa và giới hạn kích thước. Chọn **Vật liệu → Kim loại**. Đế PCB chọn độc lập.
2. Bấm **Tính và chọn anten**. Chọn dòng hợp lệ. Có thể xem trước thiết kế gốc qua Simulation Setup để kiểm tra cổng. Các chỉnh sửa thủ công trong CST hoặc Simulation Setup không chuyển vào bộ tối ưu.
3. Bấm **Optimize in CST…**. Lần đầu đặt số lượt tối đa bằng 1 rồi **Start Optimization** để kiểm tra tích hợp. Đối chiếu run_001/antenna.cst với bảng kết quả, đặc biệt đơn vị GHz, cổng 1, mặt kim loại và Gain (IEEE) dạng 3D, Abs, dBi tại f₀. Không chỉnh sửa dự án khi tiến trình đang chạy.
4. Để tìm kích thước, chạy phiên mới với ví dụ 9 lượt, bước 3%, biên ±12%, VSWR tối đa 2. Mỗi phiên bắt đầu từ hình học Auto Design đang chọn. Dừng sau lượt này chờ lệnh CST đang thực hiện hoàn tất. Khi CST bị chặn ở hộp thoại hoặc solver không trả về, kiểm tra cửa sổ CST và Messages. Có thể dừng solver trong CST, kết quả lượt bị gián đoạn có thể không đủ để đánh giá.
5. Di chuột lên dòng để xem kích thước. Mở **Thư mục CST tốt nhất** để xem antenna.cst. Có thể nạp lại best_design.json qua Simulation Setup, đặt lại dải theo job.json. Mục tiêu chưa đạt vẫn có thể có thiết kế tốt nhất trong các lượt đã thử.

## Các biến được tối ưu

| Loại | Biến |
|---|---|
| Rectangular patch | Dài, rộng patch và rộng đường cấp |
| Circular patch | Bán kính patch, giữ vị trí cổng theo tỉ lệ 0,35 R |
| Dipole | Dài một nhánh và bán kính thanh |
| Monopole | Dài và bán kính thanh |
| Yagi-Uda | Dài driven, director, reflector và hai khoảng cách từ driven tới reflector và director đầu |

Giữ cố định loại anten, kim loại, đế, kích thước ground, số director và khe cấp. Chỉ hỗ trợ các mẫu một cổng từ Auto Design. Mô hình PDF, fractal, mảng đa cổng và các bài toán phân cực chéo chưa có trong vòng lặp này.

## Mô phỏng và đánh giá

- Mỗi lượt dựng mới bằng History, cổng rời 50 Ω, HF Time Domain, biên expanded open, lưới mặc định và monitor tại f₀. Solver chạy lần lượt. S11 phức đọc từ cst.results, VSWR tính bằng (1 + |S11|) / (1 − |S11|). Lấy cực đại của |S11| trên các mẫu trong băng, nội suy biên theo độ lớn khi cần. S11 hiển thị có sàn −300 dB.
- Macro gain.bas dùng FarfieldPlot.GetMax với chế độ gain, thang dB, lưới góc 1°. Gain đỉnh chỉ kiểm tra tại tần số trung tâm và có thể nằm ngoài hướng mong muốn. Chưa đánh giá realized gain hay gain toàn dải. Cần xác nhận tên monitor Farfields\\farfield (f=...) [1] và số đo trên máy CST của bạn.
- Hai ngưỡng phối hợp trở kháng được quy về giới hạn |S11| chặt hơn. Điểm là căn tổng bình phương phần vượt ngưỡng phối hợp theo dB và phần thiếu gain theo dB, chỉ tính phần dương. Điểm 0 đạt ba mục tiêu trên dữ liệu đã lấy mẫu.
- Tìm kiếm theo từng biến quanh phương án tốt nhất. Bước và giới hạn tính theo kích thước ban đầu. Bỏ qua kích thước trùng, không hợp lệ hoặc vượt hộp X/Y/Z. Giảm nửa bước sau một vòng không cải thiện. Dừng khi đạt mục tiêu, hết lượt kể cả lượt gốc, bước dưới 0,05%, yêu cầu dừng hoặc lỗi. Không bảo đảm cực trị toàn cục. Nên kiểm tra lại độ hội tụ lưới và mật độ mẫu tần số.
- Chọn kim loại dùng chung cho các phần dẫn điện của mẫu, kể cả mặt đất. Auto Design mặc định Copper. Thiết kế patch cũ thiếu trường conductor vẫn dùng PEC. Danh sách cố định trong materials/metals.py, độc lập với vật liệu tự thêm trong Material Manager. Giá trị σ danh định theo S/m cho Copper 5,8×10⁷, Aluminum 3,5×10⁷, Silver 6,3×10⁷, Gold 4,1×10⁷, Brass 1,5×10⁷. PEC là lý tưởng. Mô hình hữu hạn dùng Kappa, εr và μr bằng 1, chưa xét lớp mạ, nhiệt độ và nhám. Kiểm tra giá trị theo hợp kim thực tế.

## Dữ liệu mỗi phiên

Thư mục dự án → optimization → opt_… chứa job.json, seed.json, history.csv, best.json, best_design.json và summary.json. Mỗi run_… giữ thiết kế, .cst, .setup.json, s11.csv, gain.bas, gain_dbi.txt và metrics.json nếu hoàn tất. Khi lỗi, xem error.json và worker.log. Không thay thế số đo bị thiếu bằng giá trị ước lượng. Nếu chưa có lượt hợp lệ sẽ chưa có best.json.

## Kiểm thử

Chạy `python -m unittest tests.test_optimization -v` trong môi trường đã cài. Kiểm thử tự động dùng API giả lập và dữ liệu tổng hợp. Việc chạy CST thật yêu cầu xác minh trên máy cài CST 2024.
