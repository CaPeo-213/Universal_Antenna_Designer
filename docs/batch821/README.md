# UAD v0.8.2.1 • Thử nghiệm nhiều bài báo

Giải nén vào thư mục mới, dùng lại môi trường Python v0.8.2, chạy python main.py. Chọn **Nghiên cứu → Batch PDF…**, chọn nhiều PDF và chọn nơi lưu. UAD tạo thư mục mới, chạy xử lý riêng từng PDF và ghi summary.csv cùng thư mục đánh số. Dừng có thể để lại thư mục dở dang của tệp đang chạy. Dùng **Extract PDF → Auto Mapping → Bảng và chú thích** để đối chiếu trang gốc khi mở lại một bài. Với dòng Pair xem cả tên chi tiết trong cột chứng cứ. Các giá trị khác nhau của cùng ký hiệu có thể thuộc các lần quét tham số khác nhau.

Có thể xử lý cả thư mục và các thư mục con trong PowerShell, chạy từ nơi có main.py. Tên thư mục kết quả phải mới để tránh ghi đè.

```powershell
python -m tools.batch_pdf "D:\AntennaPapers" "D:\UAD_results_01"
python -m unittest tests.test_batch_pdf -v
```

## Kết quả chạy trên 95 trang

Xem summary.csv, geometry.csv và các bảng NNN_values.csv ngay trong thư mục này. Chỉ lưu số liệu kiểm tra. Các bài báo không được đóng gói. Đã dùng Tesseract trong môi trường thử. Kết quả trên máy khác có thể thay đổi.

| ID | Tài liệu | Kết quả và giới hạn |
|---|---|---|
| 001 | [WiMAX](https://arxiv.org/abs/1412.8561) | Đọc 19 giá trị bảng, có cặp kích thước trong một ô. Trang 3 có bề rộng 47,43 mm và chiều cao patch 39,098 mm. Chưa ghép tỷ lệ tự động. |
| 002 | [UWB MIMO](https://arxiv.org/abs/2007.02294) | 17 số đo trong chú thích Hình 1 trang 5 và 13 số trong văn bản. Phân biệt L = 50 mm và l = 13,5 mm. Không dùng ảnh phối cảnh làm chuẩn hình học. |
| 003 | [Patch mmWave](https://arxiv.org/abs/2105.08162) | Đọc 6 giá trị, gồm chiều dày nền 0,254 mm và 5 kích thước ở trang 2. Chưa hiệu chuẩn hình. |
| 004 | Patch array 3,6 GHz | 23 nhãn số ứng viên. Một vùng trang 4 có tỷ lệ. Trong 11 liên kết tại vùng này, 5 lệch tỷ lệ. Cần kiểm tra các nhánh feed. |
| 005 | Four-Element Eight-Port MIMO | 11 giá trị bảng và 2 giá trị văn bản. Hai hình trang 6 có tỷ lệ. Mặt dưới cũng có trong bản ghép hai mặt. Kiểm tra lại hướng và tín hiệu OCR thiếu đơn vị. |
| 006 | PPEECS_24041_OF | 34 nhãn, 4 biến thể. Mẫu 1-d ghép DGS từ trang 5. Bộ chữ số tích hợp có dùng mẫu từ bài này, đây là bài thử hồi quy. |
| 007 | Future Internet | Bài về quang tử và tạo búp sóng. Chưa có bản vẽ anten đủ thông tin để hiệu chuẩn tự động. |

**Đọc báo cáo.** Mỗi mục là số quan sát, có thể trùng giá trị và không phải tỷ lệ nhận dạng chính xác. table_values gồm các giá trị bảng. caption_text gồm các số trong chú thích và văn bản. number_labels đếm nhãn số trong Math OCR. figures_with_links đếm vùng có liên kết. scaled_views đếm vùng có tỷ lệ và hình học. review là số liên kết chưa đạt trạng thái Khớp. NO_SCALE cần hiệu chuẩn thủ công nếu có bản vẽ phù hợp. CHECK_GEOMETRY cần đối chiếu hình học với bản gốc. Không tự chuyển các giá trị văn bản mơ hồ thành kích thước toàn bộ patch.

**Kiểm tra CST.** Đã tạo được chuỗi lệnh lịch sử cho 7 vùng có tỷ lệ trên 3 tài liệu, dùng mức làm thẳng 1 px. Số vùng gồm hai phía của một mẫu. PLAN_ONLY nghĩa là chỉ kiểm tra khâu chuẩn bị lệnh. Chưa chạy CST, xác nhận kích thước chế tạo hoặc mô phỏng điện từ. primary_tiles đếm phần tử trên mặt đang chọn, paired_rear_tiles đếm phần tử mặt sau ghép thêm, không tính ground kín.
