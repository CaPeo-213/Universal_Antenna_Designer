# UAD 0.8.9 · Professional CAD Workspace

Giao diện mới sử dụng cách bố trí Ribbon, Navigation Tree và Properties quen thuộc trong CST 2024. Đây là trình biên tập hình học phẳng của UAD. Bạn có thể thử các thao tác CAD khi chưa kết nối CST.

## Khởi động trên Windows

Giải nén ra thư mục riêng để giữ lại project và cấu hình cũ. Mở PowerShell trong thư mục chứa main.py. Nếu chưa có môi trường, dùng Python 3.9 x64 theo cấu hình dự án.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

![Trang bắt đầu](start.png)

- Chọn **Overview → Open CAD demo → Chỉnh hình học…** để mở mẫu bo 80 × 50 mm. Cũng có thể mở assets/demo/workspace089/design.json qua Research → Open reconstruction… Mẫu chỉ minh họa dựng hình và chưa có kết quả mô phỏng RF.
- Chọn **New CAD sketch…** để tạo bo. Chọn **BOTTOM chỉnh được** nếu cần cắt khe DGS trên mặt sau. Ground đặc cố định chỉ hỗ trợ hiển thị và xuất.
- Chọn **Áp dụng** để trả hình học về màn hình trước. Dùng **Export model…** và chọn nơi xuất mới. Mở lại design.json vừa xuất để kiểm tra. Với thiết kế tham số, đọc cảnh báo trước khi xác nhận chuyển sang hình học chỉnh trực tiếp.

## Thao tác CAD

![Bản vẽ 2D](sketch.png)

| Thao tác | Cách dùng |
|---|---|
| Chọn đối tượng | Chọn mặt, vùng hoặc khe trong Navigation Tree. Xem tọa độ, chiều dài và góc trong Properties. |
| Quét chọn | B rồi kéo từ trái qua phải để lấy các vùng nằm trọn trong khung. Kéo ngược lại để lấy cả vùng chạm khung. Chỉ xét mặt đang hoạt động. |
| Di chuyển | M rồi kéo bên trong một vùng đã chọn. Bật Tự gộp khi chạm để hợp nhất các vùng cùng mặt khi thả. Nếu chỉ chạm ở một điểm, các đường bao được giữ riêng trong nhóm liên thông. |
| Xoay cạnh | R rồi kéo đầu cạnh. Bật Bắt góc để dừng gần các góc chuẩn. Nhập góc ở Properties để đặt chính xác. |
| Vẽ theo số | Home → Rectangle, C cho hình tròn hoặc L cho đường dẫn. Nhấp điểm đầu hoặc tâm, nhập W và H, bán kính hoặc chiều dài và góc. Nhấn Vẽ theo số. |
| Boolean | Chọn vùng A, vào Modeling và chọn Union, Subtract hoặc Intersect. Vẽ B hoặc chọn vùng B có sẵn trong bảng Modeling. |
| Nhân bản | Ctrl+C sao chép cả vùng và các khe. Ctrl+V rồi nhấp vị trí tâm mới. Esc để dừng. Delete xóa sau khi xác nhận. |
| Quan sát | Lăn chuột tại điểm cần phóng. Trong 2D giữ nút giữa để dịch, nhấp đúp nút giữa để đặt lại. F11 chuyển toàn màn hình. View → Layers ẩn hoặc hiện hai bảng bên. Fit đặt lại khung nhìn. |

![Bản xem 3D](model.png)

Chuyển giữa **2D Sketch** và **3D Model** ngay trên vùng vẽ. Trong 3D, kéo chuột trái để xoay và bỏ dấu chọn từng lớp để nhìn bên trong. Ẩn lớp không xóa dữ liệu xuất. Sửa h và Cu theo mm, bấm **Cập nhật độ dày** rồi **Áp dụng**. Hoàn tác hình học không khôi phục độ dày. Nhập lại giá trị cũ hoặc Hủy để bỏ toàn bộ thay đổi trong cửa sổ.

Phiên bản này hỗ trợ một lớp điện môi và tối đa hai mặt kim loại cùng độ dày. Chỉnh biên dạng trong 2D. 3D dùng để quan sát khối dựng từ biên dạng. Không hỗ trợ dựng khối tự do hoặc stack nhiều lớp điện môi.

## Kiểm tra nhanh

1. Quét hai vùng trên TOP rồi nhấn M, kéo cả nhóm. Hoàn tác một lần phải trả lại cả hai vị trí.
2. Dùng Rectangle với W = 8 mm, H = 3 mm ở khoảng trống trong bo. Với phép thêm vùng rời, diện tích vùng mới là 24 mm².
3. Chọn BOTTOM chỉnh được trên bo mới. Chọn Subtract, C và nhập R = 3 mm tại tâm. Kiểm tra có một khe dưới BOTTOM và TOP giữ nguyên.
4. Chuyển 3D, ẩn lần lượt TOP và điện môi để nhìn khe. Thử h = 1,25 mm. Áp dụng, xuất và mở lại để kiểm tra độ dày.
5. Để kiểm tra chức năng CST, mở project thử riêng trong CST 2024, đối chiếu kích thước, vật liệu và khe sau khi dựng. Việc chạy bộ test Python không xác nhận solver CST.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_vector89 -v
.\.venv\Scripts\python.exe -m unittest discover -s tests
```
