# UAD 0.8.6 • Tham số hình học và điều khiển chuột

Giải nén vào thư mục riêng và dùng môi trường Python của bản 0.8.5.1. Không thêm thư viện mới. Tại thư mục chứa main.py, chạy

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_vector86 -v
python main.py
```

## Thử nhanh trong hai phút

1. Vào **Nghiên cứu → Mở mô hình dựng lại…**, mở `assets/demo/param086/design.json`. Mẫu này có khe U với W = 7,5 mm và L = 13 mm.
2. Chỉ vào góc trong của khe U, lăn lên vài nấc. Lăn xuống để thu nhỏ. Kéo nút giữa để dịch khung. Nhấp đúp nút giữa để đặt lại mức zoom và độ dịch. Góc xoay 3D hiện tại được giữ lại. Kéo trái trên mô hình 3D để xoay.
3. Chọn **Tham số hình học…** cạnh **Update preview**. Chọn dòng **W** trong bảng và đổi ô ngay dưới bảng thành 8. Nhấn Enter. Quan sát đường kích thước và hình dạng khe. Nếu sửa sai, chọn **Khôi phục khi mở**.
4. Với W đang chọn, nhập 7, 9 và 5 vào ba ô quét rồi nhấn **Kiểm tra và xuất CSV…**. Mỗi dòng chứa tên biến, giá trị, trạng thái hình học, số lỗ và diện tích kim loại Pattern. Các giá trị thử không thay đổi thiết kế đang mở.
5. Nhấn **Áp dụng**, kiểm tra **2D pattern** và **3D stack**, rồi **Export model…** để lưu. Mở lại design.json bằng UAD 0.8.6 để chỉnh tiếp. Hộp thoại thông số chỉ mở khi chế độ CST là Vector và bản xem trước hợp lệ.

![Khe U và kích thước điều khiển](editor.png)

## Gán tham số mới

Mở `assets/demo/vector083/shapes/design.json` để bắt đầu từ mẫu chưa gán biến. Dùng danh sách đường bao hoặc bấm vào một đỉnh. Chấm đỏ là đỉnh đầu, đoạn xanh lục là cạnh đi tới đỉnh kế tiếp. Với các ràng buộc cần hai đối tượng, chọn đỉnh thứ nhất và nhấn **Lấy mốc tại đỉnh này** trước khi chọn đỉnh thứ hai. Mốc có màu xanh lam.

| Loại | Ý nghĩa |
|---|---|
| Rộng W / Cao H | Khoảng cách giữa hai biên cực trị theo X hoặc Y của đường bao. Các nhánh bên trong không tự co giãn theo tỷ lệ. |
| Dài cạnh | Giữ hướng gốc của cạnh và điều khiển độ dài. |
| Khoảng X / Y | Khoảng cách chiếu lên trục giữa hai đỉnh. Đây không phải khoảng cách ngắn nhất giữa hai đa giác. |
| Song song / Vuông góc | Giữ hướng gốc của cạnh mốc và ép cạnh được chọn theo hướng tương ứng. |
| Đối xứng qua X / Y | Hai đỉnh đối xứng qua trục tọa độ toàn bo. |

Chọn kiểu, nhập tên và giá trị nếu có rồi nhấn **Thêm ràng buộc**. Tên bắt đầu bằng chữ ASCII, tối đa 24 ký tự, cho phép số và dấu gạch dưới. Dùng cùng tên và cùng giá trị cho các kích thước muốn điều khiển chung. Để đổi tên, xóa dòng cũ rồi thêm lại. Chọn một dòng trong bảng để sửa giá trị bằng ô dưới bảng.

Bộ giải xử lý tối đa 48 ràng buộc tuyến tính. Các cạnh ngang và dọc liên tiếp giữ chung tọa độ tương ứng. Bộ giải ưu tiên dịch chuyển nhỏ và có thể di chuyển cả hai đầu. Hai biến độc lập cùng điều khiển một độ dài sẽ bị từ chối. Xóa một ràng buộc sẽ tính lại từ hình học gốc của phiên tham số. Hãy kiểm tra các cạnh và khe hẹp trước khi lưu.

## Sửa trực tiếp và xuất CST

- Trong **Chỉnh hình học…**, lăn chuột tại đỉnh cần kéo rồi giữ chuột trái kéo đỉnh. Nếu đang có biến, UAD hỏi xác nhận trước khi chuyển sang chỉnh trực tiếp. Khi áp dụng thay đổi trực tiếp, hình học giữ kích thước đã tính và bỏ ràng buộc. Hãy xuất một bản sao trước. **Bỏ bản sửa** khôi phục mặt nạ.
- **Export model…** xuất design.json, parameters.json, macro geometry.bas, DXF, OBJ và các bản xem trước. DXF và OBJ chứa kích thước tại thời điểm xuất. Đường cong được điều khiển bằng biến dùng các đoạn thẳng lấy mẫu.
- **Generate in CST** gửi bước tạo biến và các biểu thức tọa độ vào dự án mới. Nếu chạy macro thủ công, dùng dự án trống. Trong CST kiểm tra Parameter List, sửa W từ 7,5 thành 8, Rebuild rồi đo lại khe. Kiểm tra kỹ trước khi chạy quét điện từ. Thay đổi trong CST không ghi ngược về UAD.
- CSV chỉ kiểm tra hình học trong UAD, không chạy solver, không dự đoán S11 hay gain. Chuẩn bị cổng, vật liệu và miền mô phỏng riêng. Chưa xác minh trên CST 2024 thực tế.
