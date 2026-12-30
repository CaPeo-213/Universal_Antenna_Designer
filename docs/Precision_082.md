# UAD v0.8.2 • OCR theo độ tương phản và làm thẳng cạnh

Giải nén sang thư mục mới. Dùng môi trường Python 3.9 x64 đã chạy v0.8.1 hoặc làm theo hướng dẫn trong README. Mở PowerShell tại thư mục chứa main.py.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_precision82 -v
python main.py
```

## So sánh mô hình có sẵn

Mở Nghiên cứu → Mở mô hình dựng lại, lần lượt chọn hai file trong assets/demo/PPEECS_24041_OF.

- Model_1d/design.json là mô hình v0.8.1 với 1.007 khối mặt trước và 483 khối mặt sau.
- Model_1d_clean/design.json đã xử lý 2 px, còn 776 khối mặt trước và 397 khối mặt sau. Xem cả Bottom • DGS. Trong mỗi thư mục có geometry.bas và OBJ. Kết quả là hình học gần đúng. Chưa chạy CST thật.

Khi mở JSON, chế độ Biên gốc giữ nguyên hình học lưu trong JSON. Nếu muốn so sánh các mức từ cùng nguồn, hãy mở Model_1d hoặc trích xuất lại PDF. Tránh làm thẳng nhiều lần trên cùng một bản đã xử lý.

## Xử lý PDF mới

1. Nghiên cứu → Extract PDF → chọn tài liệu gốc. Xem Math OCR để đối chiếu nhãn và đơn vị. Antenna Variants hiển thị mẫu đã tách, hoặc các hình ứng viên khi chưa tách được mẫu. Auto Mapping hiển thị các liên kết có đủ bằng chứng. Bảng kích thước được xử lý riêng.
2. UAD đọc trực tiếp nhãn văn bản trong vùng bản vẽ PDF và tìm chữ số trên ảnh dựa vào độ tương phản cục bộ, khác biệt kênh màu, nền sáng hoặc nền tối. Với ảnh, bộ đọc nội bộ tập trung vào cụm số kèm mm nằm ngang hoặc dọc. Mẫu chữ số được mở rộng bằng phông sans, serif, mono, đậm và nghiêng. Tesseract với eng vẫn hữu ích cho các ảnh khác, công thức và bảng ảnh. Các số không có đơn vị cần đối chiếu. Không suy đoán một đơn vị cho toàn bài khi chưa rõ.
3. Thử assets/demo/contrast_082.pdf. Đây là bộ kiểm thử tổng hợp 5 trang với chữ đen, trắng, xanh lục, tím và vàng, mỗi trang có 38,2 mm theo X và 12,5 mm theo Y. Kết quả trên bộ mẫu không đại diện cho mọi bài báo. Chữ quá sát đường đo hoặc bị nén, xoay xiên, ảnh chụp phối cảnh và ký hiệu đặc biệt vẫn có thể bị bỏ sót.
4. Chọn hình trong Dimension Mapping, kiểm tra tỷ lệ, mở cửa sổ tái tạo và chọn Đường biên. Biên gốc không chỉnh. Mức 1 px là mặc định khi tạo từ PDF. Chỉ thử 2 px khi vẫn còn răng cưa trên đoạn thẳng. Nhấn Update preview sau khi đổi. Kiểm tra cả hai mặt, đặc biệt là khe hẹp và đường cấp. Export model hoặc Generate in CST sử dụng hình vừa cập nhật.
5. Bộ xử lý tìm các cạnh ngang và dọc gần thẳng, đưa dao động ngắn về vị trí trung vị. UAD so sánh vùng kim loại, vùng trống, hộp bao, diện tích và điểm cấp đã chọn. Nếu kiểm tra không đạt, phần mềm giữ phương án ít chỉnh hơn. Thông báo số px chỉnh là số pixel đổi trạng thái trên cả hai lớp. Độ dịch tối đa theo từng trục phụ thuộc tỷ lệ ảnh. Với 800 px trên 102,9 mm thì 2 px tương ứng khoảng 0,257 mm. Khe nhỏ hơn vài pixel cần kiểm tra bằng số đo gốc.
6. Mô hình xuất vẫn dùng các khối chữ nhật. Các cạnh xiên, đường tròn hoặc đường cong có thể còn bậc thang. Việc giảm số khối hình học không cho biết số mesh cell hay sai số điện từ. Hãy kiểm tra cấu trúc, điểm cấp, vật liệu và thiết lập solver trước khi chạy.
