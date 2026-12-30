# UAD 0.8.3 · Dựng đường biên vector

Giải nén vào thư mục mới. Từ thư mục có main.py, kích hoạt môi trường Python 3.9 x64 rồi chạy các lệnh sau. Hai phụ thuộc mới là Shapely và mapbox-earcut.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_vector83 -v
python main.py
```

## Xem nhanh

Trong **Nghiên cứu → Mở mô hình dựng lại…**, mở design.json ở một trong hai thư mục sau.

- **assets/demo/vector083/shapes** là ảnh kiểm thử nhân tạo có bốn vùng kim loại, một khe U, một khe L, một cạnh xiên, một đĩa tròn và một bán nguyệt. Dùng mẫu này kiểm tra các bộ nhận dạng độc lập với OCR.
- **assets/demo/vector083/Antenna-1-d** là mẫu ghép hai mặt từ PPEECS. Sau làm thẳng 1 px và vector hóa 1,1 px, chương trình tìm được 17 lỗ mặt trên và 1 lỗ DGS mặt dưới. 12 đường bao vẫn dùng biên pixel để bảo toàn chi tiết nhỏ. Còn 42 đoạn xiên, cần đối chiếu các góc với ảnh gốc. Thông số vật liệu, tần số và cổng trong các ví dụ cần được kiểm tra trước mô phỏng.

## Thao tác với bài báo mới

1. Chọn **Nghiên cứu → Open PDF… → Extract PDF → Geometry → Vector** để xem đường bao theo pixel. Màu xanh chỉ biên ngoài, vàng cam chỉ lỗ, đỏ chỉ khe nghi U hoặc L. Kết quả dựa trên mặt nạ vùng dẫn. Nét chữ, đường kích thước và đồ thị có thể bị nhận nhầm. Phóng to ảnh xem trước không bổ sung độ phân giải cho ảnh nguồn.
2. Trong **Dimension Mapping**, chọn hình, kiểm tra vùng dẫn và tỷ lệ theo một kích thước đã biết. Không dùng ảnh phối cảnh làm chuẩn. Chọn **Reconstruct 2D / 3D…**.
3. Tại **CST**, thử Vector 1,1 px rồi **Update preview**. Dùng 0,75 px nếu mất góc hẹp, 1,5 px nếu cạnh còn gợn. Mức 0 giữ đường bao theo pixel của mặt nạ hiện tại, kể cả bước làm thẳng đã áp dụng. Có thể quay lại chế độ khối chữ nhật. Khi mở JSON cũ, chọn Vector để chuyển chế độ.
4. **Export model…** ghi design.json, contours.json, contours.dxf, model.obj, hình xem trước và geometry.bas ở chế độ vector. Kiểm tra diện tích, khe, hướng mặt sau và vị trí cổng. **Generate in CST** dùng cùng kế hoạch dựng hình. Nếu chạy macro thủ công, dùng dự án trống. Chưa chạy thử trên CST thật.

## Giới hạn hình học

UAD hợp nhất ô kim loại thành đa giác có lỗ, đơn giản hóa cạnh và căn đoạn gần ngang hoặc đứng. Bộ lọc kiểm tra tính hợp lệ, sai khác đối xứng tối đa 4,5% diện tích vùng và thay đổi diện tích từng đường bao tối đa 8,5% so với mặt nạ đầu vào bước vector. Nếu vượt ngưỡng, UAD giảm dung sai hoặc giữ biên gốc. Các giới hạn này không đo sai số so với anten thật.

Khe U và L được phân loại theo đường bao kín trực giao. Khe hở ra ngoài có thể là một phần của đa giác ngoài. CST dùng Extrude và Solid.Subtract cho đa giác và lỗ, Cylinder cho đường tròn. Cung tròn từng phần được chia dây cung khi dựng CST. DXF lưu ARC và CIRCLE cho đường cong đã nhận dạng. Hình có tỷ lệ hai trục khác nhau cần đối chiếu riêng.

## Chạy thử 7 PDF · 95 trang

Xem [summary.csv](summary.csv) cho số liệu trích xuất và [results.csv](results.csv) cho kế hoạch dựng hình của từng vùng có tỷ lệ. Chạy lại bằng lệnh dưới đây với thư mục đích mới.

```powershell
python -m tools.batch_pdf "D:\AntennaPapers" "D:\UAD_results_083"
```

| ID | PDF | Trang | Xem trước vector | Vùng có tỷ lệ mm | Ghi chú |
|---|---|---:|---:|---:|---|
|001|1412.8561|5|2|0|Đọc được 19 giá trị bảng|
|002|2007.02294|25|8|0|Cần chọn hình và mốc đo|
|003|2105.08162|6|1|0|Cần hiệu chuẩn|
|004|Patch array 3,6 GHz|7|3|1|Biên chứa 11 lỗ, nhãn ban đầu chỉ ghi 3 khe. Kiểm tra nhiễu và 2 ứng viên L trước khi dùng|
|005|Four-Element Eight-Port MIMO|15|4|2|Một hình ghép và một hình mặt dưới, có phần trùng nhau|
|006|PPEECS_24041_OF|11|6|4|Bốn giai đoạn 1-a đến 1-d. Bộ OCR có mẫu từ bài này|
|007|Future Internet|26|0|0|Không tìm được mặt nạ phù hợp|

24 bản xem trước là vùng ứng viên, có thể chứa hình ngoài anten. Đã tạo kế hoạch CST, chuỗi macro và lưới 3D cho 7 vùng đủ tỷ lệ ở mức 1,1 px sau làm thẳng 1 px. Cột exact_fallback đếm đường bao giữ biên pixel, commands đếm bước trong kế hoạch. Chưa xác minh độc lập kích thước thực của từng chi tiết. Trong 7 vùng có tỷ lệ, không phát hiện cung tròn, hình tròn hoặc khe U. Các trường hợp này đã được thử trên mẫu shapes. PDF gốc không kèm theo gói.
