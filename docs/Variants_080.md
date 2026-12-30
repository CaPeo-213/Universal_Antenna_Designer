# UAD v0.8.0 • Tách các biến thể anten

Giải nén sang thư mục mới và dùng môi trường Python của v0.7.9 hoặc làm theo [hướng dẫn cài đặt](Mapping_079.md). Cần Tesseract với eng để đọc nhãn đỏ. Kiểm tra bằng lệnh sau trong môi trường ảo.

```powershell
python -c "from research.equation_ocr import executable; print(executable())"
python -m unittest tests.test_stages -v
python main.py
```

1. Chọn **Nghiên cứu → Extract PDF**, trích xuất lại PPEECS_24041_OF.pdf.
2. Mở **Antenna Variants**, chọn từng mẫu trong danh sách. Chọn dòng số đo để xem khung xanh quanh nhãn gốc. Đổi sang **Hình học tách được** để kiểm tra biên kim loại. Các dòng công thức không có khung ảnh riêng.
3. **Mở Dimension Mapping** chuyển sang đúng mẫu để xem hiệu chuẩn hoặc tạo bản dựng thử. Kiểm tra đơn vị, tỷ lệ và vị trí đường cấp trước khi dùng. Số đo trên hình có thể khác kích thước mô hình do làm tròn pixel.
4. **Export all…** xuất cả antenna_variants.csv. Cột box dùng tọa độ pixel trái, trên, phải, dưới của ảnh nhãn riêng. Số hình CSV là thứ tự vùng đã tách trên trang. Tra chú thích để biết số hình trong bài.

## Ví dụ PPEECS_24041_OF

Xem thư mục assets/demo/PPEECS_24041_OF. Các ảnh đen trắng là biên dạng gần đúng được tách tự động. Vùng tối biểu thị kim loại mặt trên. Số liệu dưới đây tính bằng mm, đo từ mép nền trái khi nhìn như hình trong bài.

| Mẫu | Nền vuông | Trái + Wf + phải | Tâm cấp | Cấu trúc |
|---|---:|---|---:|---|
| 1-a | 50 | 16,6 + 1 + 32,4 | 17,1 | Một patch biến đổi, bậc 7,4 và 3,7, khoảng ngang 6,4 |
| 1-b | 80 | 31,6 + 1 + 47,4 | 32,1 | Thêm 4 bản sao tỷ lệ 0,5, bậc mới 1,9 |
| 1-c | 100 | 41,6 + 1 + 57,4 | 42,1 | Thêm 12 bản sao tỷ lệ 0,25 so với gốc, bậc mới 0,9 |
| 1-d | 102,9 | 42,2 + 1 + 59,7 | 42,7 | Khoét tâm các mô-đun, DGS ở mặt sau |

Hình 3 trang 3 cho ba giai đoạn đầu. Hình 11 trang 6 cho mẫu tối ưu. Bảng 1 và 2 chứa kết quả RF. Không dùng tần số hoặc S11 làm số đo. Văn bản trang 2–3 nêu FR-4, εr = 4,3, tanδ = 0,025, nền dày 1,6 và PEC dày 0,035. Chọn lại các thông số này trong cửa sổ dựng. Với 1-a/b/c chọn mặt đất kín. Với 1-d cần dựng riêng mặt đất khuyết theo Hình 10 và mục 6, dùng biên dạng bức xạ phóng 1,1 lần để trừ khỏi mặt đất. Phần khoét trên patch dùng hệ số 0,25. Hình 11 ghi dịch trái 0,8, văn bản ghi 0,82. Không trừ thêm độ dịch từ tọa độ tâm đã đo trên hình tối ưu.

Hình 2 và phương trình (1) trang 2 cho bước x/8 và x/4. Ghép 3,7 và 7,4 cho x ≈ 29,6. Chiều dài đường biên một cạnh Lt = 2x ≈ 59,2. Chu vi mô-đun gốc 8x ≈ 236,8. Kích thước cạnh cơ sở của bản sao 0,5 và 0,25 lần lần lượt khoảng 14,8 và 7,4. Các kết quả tính không phải kích thước bao toàn anten. Wf của 1-a được đối chiếu bằng phép trừ và văn bản do hai nhãn gần nhau. Nhãn 6,4 đã kiểm tra trực quan là mm.

## Giới hạn

Bộ tách tự động mới dành cho ảnh raster nền vuông sáng, kim loại xám liên thông, nhãn đỏ theo hai trục và đường cấp từ cạnh dưới. Bộ đọc kiểm tra hai cạnh bằng nhau và phép cộng chiều ngang. Khi không đủ bằng chứng, dùng Geometry, Math OCR hoặc Auto Mapping. Tên mẫu dựa trên thứ tự trong chú thích hoặc văn bản, đọc hình từ trái sang phải rồi từ trên xuống. Hãy kiểm tra thứ tự và các bảng có nhiều cột. Bảng có tên mẫu cụ thể được hiển thị riêng để đối chiếu. Công thức áp dụng theo mẫu fractal đã nhận diện. Khe hẹp, ký hiệu che biên và chi tiết nhỏ có thể bị mất hoặc dính. UAD khôi phục đoạn cấp bị nhãn cắt qua theo vị trí và bề rộng đã đối chiếu. Không tự dựng DGS từ ảnh mặt trước. Chưa xác minh kết quả điện từ trên CST.
