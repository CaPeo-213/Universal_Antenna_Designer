# UAD 0.8.5 • Chỉnh hình học trực tiếp

Dùng môi trường Python x64 của bản 0.8.4. Giải nén vào thư mục mới, mở PowerShell tại thư mục chứa main.py và kích hoạt môi trường ảo. Các thư viện giữ nguyên.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_vector85 -v
python main.py
```

## Thử với khe U

1. Mở **Nghiên cứu → Mở mô hình dựng lại…** và chọn `assets/demo/vector083/shapes/design.json`. Với bản dựng từ PDF khác, chọn chế độ **Vector** trong mục **CST** rồi nhấn **Update preview**.
2. Nhấn **Chỉnh hình học…** và chọn **TOP • Vùng 1 • Khe 1**. Chỉnh W thành 7,5 mm và H thành 13 mm, rồi nhấn **Đổi kích thước khe quanh tâm**. Dùng dấu thập phân theo cài đặt Windows.
3. Nhấn **Áp dụng**. Xem lại thẻ 2D và 3D. Nhấn **Export model…** để lưu thiết kế. Đóng cửa sổ dựng hình trước khi xuất sẽ mất thay đổi chưa lưu.
4. Mở lại design.json trong thư mục vừa xuất. Có thể đối chiếu với `assets/demo/editor085/design.json` đã chỉnh sẵn. Dùng bản 0.8.5 để mở các bản sửa vì bản cũ có thể bỏ qua trường edited_mm.

![Thao tác chỉnh khe U](editor.png)

## Cách điều khiển

- Chọn đường bao theo tên hoặc bấm gần một đỉnh. Thẻ TOP và BOTTOM trong danh sách phân biệt hai mặt. Kính lúp giúp chọn đúng đỉnh trên biên dày đặc. Tắt chế độ zoom hoặc pan trên thanh công cụ trước khi kéo.
- Kéo chấm đỏ rồi thả chuột hoặc nhập X, Y và nhấn **Đặt tọa độ**. Gốc tọa độ tại tâm bo, trục Y hướng lên. Tùy chọn giữ cạnh ngang/dọc có thể dịch cả đỉnh kề. Tắt tùy chọn này nếu muốn chỉ đổi một đỉnh.
- Đoạn xanh lục từ đỉnh đỏ đến đỉnh kế tiếp là cạnh đang chỉnh. **Đặt chiều dài** giữ đỉnh đầu, di chuyển đỉnh cuối theo hướng cũ. **Chèn trung điểm** thêm một đỉnh giữa cạnh đó.
- W/H là kích thước khung bao toàn khe kín. Khi đổi W/H, các nhánh trong khe cũng co giãn theo. Để chỉnh một nhánh, chọn đỉnh hoặc cạnh tương ứng. Với khe mở ra mép, chỉnh các đỉnh của biên ngoài.
- **Dịch chuyển** cộng ΔX và ΔY vào tọa độ cả đường bao. Khi chọn biên ngoài, các khe bên trong cũng di chuyển theo. **Xóa vùng / khe** xóa một đảo dẫn hoặc lấp một khe kín. Cần giữ tối thiểu một vùng dẫn trên mỗi mặt đã dựng.
- **Ctrl+Z** hoàn tác tối đa 30 thao tác trong lần mở trình sửa hiện tại. **Ctrl+Y** làm lại. **Hủy** bỏ các thao tác kể từ khi mở hộp thoại này. **Bỏ bản sửa** ở cửa sổ dựng hình khôi phục từ mặt nạ sau khi xác nhận.

## Kiểm tra trước khi đưa vào CST

UAD kiểm tra biên bo, cạnh suy biến, đa giác tự cắt, khe vượt vùng dẫn, vùng chồng lấn và tiếp xúc cổng đã khai báo. Đây là kiểm tra hình học. Vẫn cần kiểm tra bề rộng đường dẫn, khoảng cách cách điện, vật liệu, chiều mặt sau và kích thước thực.

Dữ liệu edited_mm dùng chung cho xem trước, contours.json, contours.dxf, model.obj và geometry.bas. Các đường tròn và cung đã sửa được biểu diễn bằng đoạn thẳng. Hình tròn chưa sửa giữ cách dựng Cylinder. Ground đặc tự tạo không nằm trong danh sách chỉnh sửa. Mặt nạ gốc được giữ để khôi phục và tạo vector_review.png. Bản đồ sai khác bao gồm cả thay đổi thủ công.

Khi đang giữ bản sửa, chức năng so sánh dung sai, chọn kiểu dựng, làm thẳng và lật mặt sau bị khóa. Xuất một bản sao trước khi bỏ bản sửa nếu muốn so sánh các cấu hình khác. Kiểm tra macro trong dự án trống trước khi chạy mô phỏng. Chưa xác minh trên CST 2024 thực tế.
