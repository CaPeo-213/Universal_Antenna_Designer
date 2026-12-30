# UAD 0.8.7 • Advanced CAD Editor

Giải nén vào thư mục riêng. Giữ lại môi trường Python của bản 0.8.6. Tại thư mục có main.py, sau khi kích hoạt môi trường, chạy

```powershell
python -m unittest tests.test_vector87 -v
python main.py
```

## Thử bắt góc trên một cạnh

1. Chọn **Nghiên cứu → Mở mô hình dựng lại…**, mở `assets/demo/cad087/design.json` và nhấn **Chỉnh hình học…**. Đây là mẫu hình học nhân tạo, chưa thiết kế cho một dải tần cụ thể. Nếu dùng mẫu khác, chọn chế độ Vector rồi nhấn **Update preview**.
2. Đỉnh đỏ là tâm xoay. Đoạn xanh nối đỉnh này tới đỉnh kế tiếp là cạnh đang chọn. Kéo **hình thoi cam** giữa cạnh đầu tiên lên trên. Nét đứt cho thấy vị trí mới trước khi thả. Khi hiện **BẮT +90°**, thả chuột để xác nhận. Dùng Ctrl+Z và thử lại ở −90° hoặc ±180°. Khi cạnh quá ngắn để bấm vào hình thoi, hãy lăn chuột để phóng to hoặc chọn **Xoay cạnh** rồi kéo trong khung vẽ.
3. Trong thanh bên, chọn **Góc theo trục +X** và nhập 37,5° hoặc 37.5° theo dấu thập phân trên máy, sau đó nhấn **Đặt góc**. Đỉnh đỏ và chiều dài cạnh giữ nguyên. Có thể nhập tới bốn chữ số thập phân. Giá trị nhập tay không bị bắt về mốc gần nhất.
4. Chọn **Áp dụng**, kiểm tra 2D và 3D. Dùng **Export model…** để lưu lại design.json, DXF, OBJ và macro CST. Đóng cửa sổ dựng hình trước khi xuất sẽ mất thay đổi chưa lưu.

![Hình thoi cam và trạng thái bắt góc 90 độ](angle.png)

## Góc và ngưỡng giữ

- Trong chế độ theo trục +X, 0° hướng phải, +90° hướng lên, −90° hướng xuống và ±180° cùng hướng trái. Khi kéo qua đường phân cách +180°/−180°, dấu được giữ trong lúc bắt góc. Sau khi thả, hướng trái có thể hiển thị +180° cho cả hai cách nhập.
- **Góc rẽ từ cạnh trước** dùng hướng từ đỉnh trước đến đỉnh đỏ làm mốc. 0° là đi thẳng. ±90° là rẽ vuông góc. 180° quay ngược, có thể chồng lên cạnh trước và bị từ chối.
- Mặc định tới cách mốc 4° thì cạnh khựng lại. Kéo lệch quá 8° để thoát mốc. Có thể đổi ngưỡng bắt từ 0,5° đến 15°. Ngưỡng nhả gấp đôi ngưỡng bắt. Đây là hiệu ứng giữ hình học khi kéo. Con trỏ vẫn di chuyển tự do.
- Giữ **Alt** để tạm bỏ bắt góc, bắt đỉnh và bám lưới. Bỏ chọn **Giữ cạnh ngang / dọc liền kề** nếu muốn kéo tự do một góc chữ nhật. Khi kéo đỉnh tự do, hướng xét bắt là từ đỉnh trước đến đỉnh đang kéo. Khi xoay bằng hình thoi, hướng xét bắt là từ đỉnh đỏ đến đỉnh sau.
- **Dịch cạnh** tịnh tiến đồng thời hai đầu cạnh xanh. Mốc góc trong chế độ này áp dụng cho hướng kéo, tính từ +X. Để đổi hướng của cạnh, dùng **Xoay cạnh**.

## Công cụ khác

| Thao tác | Cách thực hiện |
|---|---|
| Zoom và di chuyển | Lăn tại vị trí con trỏ. Kéo nút giữa để dịch, nhấp đúp nút giữa để đặt lại. Tắt kính lúp hoặc công cụ pan trên thanh Matplotlib trước khi chỉnh. |
| Bắt đỉnh | Chọn điểm có sẵn trong bán kính 10 pixel. Khi cả hai chế độ cùng bật, ưu tiên đỉnh gần trước khi làm tròn vào lưới. |
| Bám lưới | Bật và đặt bước theo mm. Khi thu nhỏ, một số đường lưới được ẩn bớt để dễ quan sát. Bước bắt điểm giữ nguyên. |
| Chọn nhóm | Ở **Chọn / kéo đỉnh**, giữ Shift rồi nhấp từng đỉnh trên cùng mặt. Kéo một đỉnh đã chọn hoặc nhập ΔX, ΔY và nhấn **Dịch chuyển**. Esc xóa lựa chọn và hủy nét đang vẽ. |
| Đo hai điểm | Nhấp hai vị trí để đọc D, ΔX, ΔY, góc theo +X. Đo không thay đổi mô hình. |
| Sao chép | Chọn đường bao, nhập ΔX và ΔY, nhấn **Sao chép theo ΔX / ΔY**. Biên ngoài sao chép cả vùng cùng các khe. Khe được sao chép trong cùng vùng dẫn. |
| Đối xứng | **Qua X** đổi dấu Y, **Qua Y** đổi dấu X. Áp dụng cho toàn bộ các vùng dẫn và khe của cả hai mặt, quanh tâm bo. Kiểm tra lại vị trí cổng sau khi lật. |
| Khe chữ nhật | Chọn đúng vùng dẫn, nhấp hai góc đối diện trong vùng kim loại. |
| Khe tròn | Nhấp tâm rồi nhấp điểm trên đường tròn. Đường tròn mới được xấp xỉ bằng 96 đoạn thẳng. |
| Khe đa giác | Nhấp từng đỉnh rồi nhấn **Khép khe** hoặc nhấp lại đỉnh đầu. Cần ít nhất ba đỉnh. |
| Hoàn tác | Ctrl+Z và Ctrl+Y. Mỗi lần xoay, dịch nhóm, thêm khe, sao chép hoặc lật được tính là một bước. |

Khe mới phải kín và nằm trong vùng dẫn. UAD kiểm tra hình học sau khi thả chuột, giữ trạng thái trước đó khi hình tự cắt, vượt biên bo, chồng lấn hoặc mất tiếp xúc cổng đã khai báo. Thao tác sửa trực tiếp cố định hình dạng hiện tại của thiết kế có tham số và bỏ các ràng buộc khi nhấn Áp dụng. Xuất bản sao trước để giữ thiết kế tham số. Thông số góc nhập ở đây dùng để sửa hình học một lần, không tạo biến góc trong CST.

Tệp mẫu và các bài kiểm tra dùng hình học ở cấp ứng dụng. Cần kiểm tra thêm trên Windows và CST Studio Suite 2024 trước khi chạy mô phỏng thực tế.
