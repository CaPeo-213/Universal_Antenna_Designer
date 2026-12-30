# UAD 0.8.4 • So sánh dung sai vector

Giải nén sang thư mục riêng. Trong thư mục có main.py, dùng môi trường Python 3.9 x64 của v0.8.3. Bản này giữ nguyên các gói phụ thuộc.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_vector83 tests.test_vector84 -v
python main.py
```

1. Chọn **Nghiên cứu → Mở mô hình dựng lại…** rồi mở `assets/demo/vector083/Antenna-1-d/design.json`.
2. Nếu dùng thiết kế dạng khối, chọn Vector ở mục CST. Sau khi sửa thông số, nhấn **Update preview** để mở lại nút **So sánh vector…**.
3. Đặt ngưỡng và chọn tiêu chí. **Ít đỉnh nhất** phù hợp khi cần giảm kích thước đường bao. **Ít cạnh xiên khi giảm đỉnh** dùng cho hình nhiều góc vuông. Chế độ này xét các mức giảm được số đỉnh so với 0 px khi có thể, rồi ưu tiên ít cạnh xiên. Tránh dùng tiêu chí này nếu mẫu có nhiều cạnh nghiêng chủ ý.
4. Chọn từng dòng, dùng kính lúp xem kỹ vùng cấp nguồn và khe hẹp. Màu xanh lục chỉ phần kim loại thêm vào, đỏ chỉ phần mất đi. Nút **Áp dụng dòng đang chọn** sử dụng dòng bạn chọn, kể cả khi vượt ngưỡng gợi ý. **Hủy** giữ nguyên thiết kế.
5. **Export model…** xuất thêm vector_review.json và vector_review.png cho mức đã áp dụng. Tệp design.json lưu dung sai để mở lại. Ngưỡng và tiêu chí gợi ý chỉ dùng trong hộp thoại hiện tại.

![So sánh hai mặt Antenna-1-d](review.png)

## Kết quả mẫu Antenna-1-d

| Dung sai (px) | Đỉnh | Lỗ | Cạnh xiên | Sai khác lớn nhất (%) |
|---:|---:|---:|---:|---:|
|0|2926|18|0|0|
|0,75|2779|18|70|0,0597|
|1,1|2654|18|42|0,2764|
|1,5|2516|18|108|0,2968|

Ngưỡng mặc định 1% là gợi ý thao tác. Với mẫu này, chọn 1,1 px để hạn chế cạnh xiên trong các phương án giảm số đỉnh. Mức 0 px giữ bậc thang pixel. Bộ dựng có thể giảm dung sai cục bộ để giữ đường bao hợp lệ.

Sai khác mỗi mặt bằng tổng diện tích thừa và thiếu chia cho diện tích kim loại trên mặt nạ của mặt đó. UAD dùng mặt có tỷ lệ cao nhất để xét ngưỡng. Mốc so sánh là mặt nạ hiện tại sau các bước làm sạch, trước khi vector hóa. Mặt phẳng ground đặc được tạo thêm không tham gia. Đường cong được tính bằng đa giác lấy mẫu. Độ dày nét màu trên hình chỉ phục vụ quan sát.

Chỉ số này không đánh giá lỗi OCR, tỷ lệ mm, sai lệch so với anten thật hoặc đáp ứng RF. Kiểm tra riêng các khe hẹp, đường cấp và chiều mặt sau trước khi tạo dự án CST. Chưa xác minh bằng CST 2024 trên Windows.
