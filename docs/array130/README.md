# UAD v1.3.0 · Array Antenna Designer Pro

Giải nén vào thư mục mới. Giữ nguyên dự án cũ và các thiết kế đã lưu. Mở PowerShell tại thư mục chứa main.py. Nếu dùng môi trường Python 3.9.13 đã kích hoạt, bỏ qua hai lệnh đầu.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest tests.test_array130 -v
python main.py
```

SciPy 1.13.1 cung cấp cửa sổ Taylor và Chebyshev. Có thể tính AF và xuất macro khi chưa kết nối CST.

## Tạo mảng

1. Nhấn Ctrl+L để mở Antenna Library. Danh mục chung gồm 19 mẫu gốc, 42 mẫu phẳng, 8 cấu hình Fractal Pro và một lưỡng cực chéo. Đây là 70 mục có thể chọn, trong đó có các biến thể cùng họ.
2. Chọn mẫu, nhấn Tính lại nếu đã đổi thông số rồi mở **Array Pro…**. Có thể chuyển thiết kế từ Fractal Pro hoặc nạp design.json của một mẫu được hỗ trợ. Hình trích xuất PDF tự do chưa hỗ trợ làm phần tử.
3. Chọn kiểu mảng, tần số GHz và đơn vị. Khi đổi tần số, phần tử giữ nguyên kích thước. Khoảng cách tính theo λ thay đổi theo bước sóng trong không gian tự do. Chọn mm để giữ kích thước vật lý. Kiểm tra giá trị khởi tạo vì phần mềm có thể tăng bước theo kích thước bo.
4. Chọn góc lái θ từ +Z, φ từ +X về +Y. Đặt φ của lát cắt trùng φ lái để xem búp chính. Nhấn **Tính từ thông số** để tạo lại trọng số tự động. Lệnh này thay mọi chỉnh sửa thủ công.
5. Trong **Cổng và trọng số**, nhập biên độ tuyến tính không âm và pha theo độ, rồi nhấn **Áp dụng bảng**. Mỗi kênh phải có ít nhất một cổng đang hoạt động. Với ±45°, cổng lẻ thuộc +45°, cổng chẵn thuộc −45°. Chọn kênh để xem AF riêng.
6. **Export…** tạo thư mục mới. Dùng **Mở array.json…** để khôi phục cả bảng. Lưu trước khi thay cấu hình hoặc đóng cửa sổ.

![Mảng tuyến tính](array.png)

## Bốn ví dụ và cách kiểm tra

Mở array.json trong từng thư mục con của assets/demo/array130. Mỗi ví dụ có macro, bảng cổng, lát cắt CSV và chỉ số JSON.

| Thư mục | Cấu hình | Kết quả cần kiểm tra |
|---|---|---|
| Linear | 8 patch theo X, dx = 0,5λ, Uniform | φ = 0°, đỉnh 0°, HPBW khoảng 12,8°, SLL khoảng −12,8 dB. Đổi θ thành 25° và tính lại để kiểm tra hướng lái. |
| Rectangular | 4 × 2 lưỡng cực chéo | 8 vị trí và 16 cổng. Đổi pha cổng 1 rồi kiểm tra kênh −45° giữ nguyên. |
| Circular | 8 monopole in, R = 0,9λ | Các tâm nằm trên vòng tròn XY, bắt đầu tại +X. Các phần tử cùng hướng. |
| Conformal | 6 × 2 patch khe U, Taylor, θ = 20° | Hai hàng dọc Y. dx đo theo cung trụ, từng phần tử phẳng xoay theo pháp tuyến. |

![Mảng hai phân cực](Rectangular.png)
![Vòng tròn](Circular.png)
![Mặt trụ](Conformal.png)

## Đọc kết quả

AF dùng tổng phức của các nguồn đẳng hướng tại tâm tham chiếu, quy ước pha truyền +k r·u và pha lái −k r·u₀. Taper áp dụng theo chỉ số từng hàng và cột, riêng vòng tròn theo thứ tự phần tử. Mức suy giảm đặt cho cửa sổ không bảo đảm SLL thực tế. Kiểm tra búp phụ khi bước phần tử lớn hoặc quét góc rộng.

Lát cắt θ từ −90° đến 90° có bước 0,1°. HPBW nội suy tại hai điểm nửa công suất. SLL lấy cực đại ngoài các cực tiểu đầu tiên quanh đỉnh chính trong phần lát cắt nhìn thấy. Giá trị thiếu được ghi null. Mặt 3D lấy mẫu θ mỗi 2° và φ mỗi 4°. Lát cắt và mặt 3D chuẩn hóa riêng theo đỉnh. Các kết quả không bao gồm giản đồ phần tử, phân cực vector, tổn hao hay ghép tương hỗ. Không suy ra gain dBi, cách ly, S11 hoặc CPD từ AF.

![Lát cắt](cut.png)
![Hệ số mảng](af.png)

## Dựng CST 2024

Kết nối CST trong UAD rồi chọn **Generate in CST…** với tên dự án mới. Hoặc chạy array.bas trong một dự án trống. Chỉ chọn một cách cho mỗi dự án. Mô hình dùng từng phần tử riêng, kể cả bo và ground nếu có. Thanh tròn và đường cong được xấp xỉ bằng đa giác. Mẫu lưỡng cực chéo dùng hai lưỡng cực đặt lệch cao độ, chưa bao gồm balun hoặc chảo phản xạ.

Kiểm tra vật liệu, khe cấp nguồn, tiếp xúc kim loại, hướng và số cổng theo ports.csv trước khi chạy. Điểm cấp mặc định là điểm khởi tạo thiết kế. Dải dựng ban đầu là 0,8–1,2 lần tần số chọn. Macro và API tạo cổng độc lập. Đặt biên độ và pha theo ports.csv khi khai báo kích thích hoặc tổ hợp kết quả trong CST. UAD không tự chạy solver. Cần kiểm chứng bằng CST trên Windows, đặc biệt với các phần tử đã xoay.

Giới hạn 128 phần tử mỗi chiều và 256 vị trí tổng cộng. Khi hộp bao định hướng chạm hoặc chồng nhau, hãy tăng khoảng cách hoặc bán kính. Kiểm tra này có thể chặn cả hình không giao nhau nhưng hộp bao giao nhau. Mảng quá phức tạp có thể chỉ hiện hộp bao trong khung 3D. Nếu vượt giới hạn xuất hoặc chạm nhau, vẫn lưu được JSON, CSV và ảnh từ giao diện. Xem README.txt trong thư mục xuất để biết lý do thiếu macro.
