# UAD 0.8.8 • CAD Sketch & Boolean Operations

Giải nén vào thư mục riêng, kích hoạt môi trường ảo của UAD 0.8.7. Giữ lại thư mục dự án và thiết kế cá nhân. Không thêm thư viện phụ thuộc.

```powershell
python -m unittest tests.test_vector88 -v
python main.py
```

## Thử tự gộp

1. Vào **Nghiên cứu → Mở mô hình dựng lại…** và mở `assets/demo/sketch088/design.json`. Đây là mẫu kiểm tra hình học có hai vùng đồng trên cùng một mặt.
2. Nhấn **Chỉnh hình học… → Kéo cả hình**. Giữ **Tự gộp khi chạm** ở trạng thái bật. Lăn chuột để phóng to tại vị trí con trỏ.
3. Kéo từ bên trong thanh bên phải sang trái 8 mm. Khi viền xanh và **THẢ ĐỂ GỘP** xuất hiện, thả chuột. Kéo sâu hơn để thử chồng lấn. Thả ở vị trí còn khe hở để giữ hai vùng riêng.
4. Kiểm tra cây TOP còn một vùng với một lỗ tròn. Nhấn Ctrl+Z để tách lại và Ctrl+Y để gộp lại. Để thử bằng số, chọn Vùng 2 sau khi hoàn tác, nhập ΔX = −8 và ΔY = 0 trong tab Sketch / Boolean rồi nhấn **Dịch A**.
5. Nhấn **Áp dụng** để cập nhật 2D và 3D. **Export model…** lưu thiết kế, đường bao DXF, OBJ và macro CST. Để tiếp tục chỉnh, mở lại design.json trong thư mục xuất.

![Kéo thanh dẫn tới cạnh patch](drag.png)

**Tự gộp** được xác nhận lúc thả chuột. Hai vùng chung một đoạn biên hoặc giao nhau có diện tích sẽ hợp thành một vùng đồng. Khe bên trong được giữ trừ phần bị đồng mới phủ. Khi chỉ chạm tại một điểm, cây hiển thị nhóm chạm điểm. Kéo cả nhóm khi bật tự gộp. DXF và CST vẫn có hai đường bao riêng. Nếu cần nối điện có bề rộng thực, hãy kéo chồng lên nhau hoặc vẽ đường dẫn bằng Line. TOP và BOTTOM luôn độc lập.

**Hút cạnh** mặc định tắt để giữ các khe nhỏ. Khi bật, lúc kéo cả vùng, phần mềm đưa hình tới biên gần nhất nếu cách tối đa 6 pixel hiển thị. Khoảng cách theo mm thay đổi theo mức zoom. Giữ Alt để bỏ hút cạnh và lưới. Tắt tự gộp để tách nhóm chạm điểm khi kéo. Khi tắt, nếu kết quả tạo hai hình chồng lấn hoặc chung cạnh, thao tác được từ chối. Không tự thêm đồng qua khoảng hở.

## Bắt đầu thiết kế mới

Vào **Thiết kế → Phác thảo CAD mới…**, nhập chiều rộng, chiều cao bo và kích thước vùng đồng ban đầu. Mặc định bo 80 × 60 mm, vùng đồng 24 × 16 mm tại tâm, ground đặc mặt sau. Kiểm tra FR4, độ dày và tần số trước khi xuất. Nhấn **Chỉnh hình học… → Sketch / Boolean**. Chọn **Thay vùng A bằng B** nếu muốn thay hình chữ nhật ban đầu bằng hình mới. Mặt nạ dự phòng dùng lưới 800 × 800, kích thước chính xác lưu bằng tọa độ vector. Bỏ bản sửa sẽ dựng lại từ mặt nạ.

## Các công cụ

| Công cụ | Cách dùng |
|---|---|
| Cây đối tượng | Chọn mặt, vùng hoặc khe bằng cách nhấp vào tên vùng hoặc khe dưới TOP/BOTTOM. Mặt ground đặc không có đường bao chỉnh trực tiếp. |
| Rectangle / Circle | Nhấp hai góc đối diện hoặc tâm và một điểm trên đường tròn. |
| Polygon | Nhấp các đỉnh, chọn **Khép hình** hoặc nhấp lại đỉnh đầu. Esc hủy nét. |
| Line | Đặt **Rộng Line** theo mm rồi nhấp hai đầu để tạo đường đồng thẳng có bề rộng và đầu phẳng. |
| Thêm đồng | Vẽ vùng mới. Tự gộp áp dụng với vùng đồng chạm trên cùng mặt. |
| Union / Subtract / Intersect | Chọn A trên cây, chọn phép tính rồi vẽ B. Kết quả lần lượt là hợp, A trừ B, hoặc phần chung. A trừ B có thể tạo khe hở ra biên hoặc chia vùng. Nếu B đã có sẵn, chọn trong **B có sẵn**, nhập ΔX, ΔY để dịch B và nhấn **Dùng B**. Phép tính dùng hết B. Nếu cần giữ B, hãy sao chép trước. Hoàn tác bằng Ctrl+Z. |
| Fillet / Chamfer | Chọn **Chọn / kéo đỉnh** trong danh sách dưới bản vẽ, nhấp đỉnh. Nhập bán kính bo hoặc độ dài vát dọc hai cạnh vào **R / vát / offset**. |
| Offset | Chọn vùng hoặc khe. Số dương nới rộng đối tượng được chọn, số âm thu nhỏ. Khi chọn toàn vùng, nới rộng đồng sẽ thu hẹp lỗ. |
| Trim / Extend | Chọn đỉnh đỏ để xác định cạnh xanh. Chọn công cụ rồi nhấp hai điểm để xác định đường chuẩn kéo dài vô hạn. Đầu cuối cạnh xanh được cắt ngắn hoặc kéo dài tới giao điểm. Đỉnh đỏ giữ nguyên, cạnh kế bên thay đổi theo. |
| Mảng thẳng | Nhập số phần tử gồm cả bản gốc và bước ΔX, ΔY. Mảng sao chép cả vùng và các lỗ. |
| Mảng tròn | Hai ô ΔX và ΔY lúc này là tọa độ tâm X, Y. Nhập bước góc giữa hai phần tử. Ví dụ 4 phần tử cách 90° quanh (0,0). Chọn vùng lệch tâm để tránh chồng hình. |
| Bắt điểm | **Bắt đỉnh** dùng các đỉnh hiện có. **Trung điểm / tâm / giao** bắt trung điểm, tâm đường tròn nhận dạng được và giao của nét đang vẽ với biên đồng gần con trỏ. Ô vuông tím chỉ vị trí bắt. Giữ Alt để kéo tự do. |

Các đường tròn mới được xấp xỉ bằng 96 đoạn. Fillet dùng các dây cung. Góc và kích thước nhập trong Sketch tạo hình học cố định. Khi áp dụng chỉnh trực tiếp lên thiết kế tham số 0.8.6, các ràng buộc cũ bị bỏ. Hãy xuất bản sao trước. Kết quả rỗng, vượt biên, sai hình học hoặc mất tiếp xúc cổng sẽ bị từ chối. Khi thay đổi liên kết giữa các vùng dẫn, cần kiểm tra lại cổng và khe cấp điện.

Đã thử ở mức ứng dụng và xuất macro. Chưa chạy trên CST 2024 thực tế. Mô hình mẫu chưa được tối ưu RF.
