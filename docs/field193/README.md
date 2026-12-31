# UAD v1.9.3 · Field & Radiation Analyzer

Vào **Kết quả → Field & Radiation Analyzer**. Chạy theo [hướng dẫn cài đặt Windows](../../README.md). Từ thư mục có main.py, dùng Python 3.9 x64 trong môi trường ảo và cài lại dependencies.

```powershell
python -m pip install -r requirements.txt
python -m unittest tests.test_field193 -v
python main.py
```

## Kiểm tra trong 3 phút

1. Bấm **Mẫu ±45°**. Nút này xóa dữ liệu khỏi bộ xem và khôi phục ngưỡng mặc định. Dữ liệu tổng hợp P45.ffs, M45.ffs và panel.s2p nằm trong thư mục này. Mong đợi 4 PASS và 2 FAIL. Hai dòng tại 4 GHz có S21 = −19 dB và độ lệch búp sóng ±4°. Không dùng dữ liệu mẫu làm kết quả nghiệm thu thiết bị.
2. Bấm **Đối chiếu CST**, chọn [reference_example.csv](reference_example.csv). Đây là số liệu mẫu làm tròn để thử phép trừ. Với kết quả thật, thay bằng giá trị bạn đọc từ CST cho đúng monitor, cổng, tần số, hệ trục và định nghĩa. Sai lệch bằng UAD trừ giá trị đối chiếu.
3. Sang **02 Bức xạ**. Chọn P45, 3,8 GHz, Gain, 3D rồi **Phát**. Xem ví dụ [quay mẫu 3D](pattern.mp4) và [quét tần số](frequency.gif).
4. Sang **01 Trường điện từ**, chọn E-field → Mẫu trường. Chọn XY, Z = 0, bật Vector và Theo pha. Bấm Phát hoặc nhập pha. Thử XZ và YZ. Đổi loại trường rồi bấm Mẫu trường để nạp ví dụ khác.

![Bảng trạm gốc](panel.png)

## Đọc dữ liệu trường đã xuất từ CST

Chọn đúng kết quả và cổng trong CST, xuất ASCII/CSV trên lưới Cartesian. Mỗi tệp chỉ có một tần số và một trạng thái kích thích. Đơn vị tọa độ là mm. Hỗ trợ khoảng trắng, tab, dấu phẩy hoặc chấm phẩy, dấu chấm thập phân. Chọn loại trường và thứ tự cột trước khi mở. UAD không tự chuyển đơn vị hay nhận biết loại trường từ tệp.

| Dạng dữ liệu | Cột theo thứ tự |
|---|---|
| Vô hướng | x y z giá_trị |
| Vector thực | x y z Vx Vy Vz |
| Vector phức ReIm | x y z Xre Xim Yre Yim Zre Zim |
| Vector phức ReXYZ | x y z Xre Yre Zre Xim Yim Zim |

Xem E.csv, H.csv, Js.csv, J.csv, Flow.csv và Loss.csv. Các đơn vị tương ứng là V/m, A/m, A/m, A/m², W/m² và W/m³. Power loss ở đây là mật độ tổn hao thể tích. Dữ liệu bề mặt chỉ vẽ được trên lát có đủ điểm. Mặt cắt chọn các tọa độ thực có trong tệp, không nội suy giữa hai lớp. Lưới không đầy đủ hiển thị bằng điểm. Màu thể hiện độ lớn vector 3D, mũi tên lấy hai thành phần nằm trong mặt phẳng. Khi quét pha, UAD lấy phần thực của V·exp(jφ) rồi tính độ lớn. Chỉ trường phức mới có hoạt ảnh theo pha. Với trường thực hoặc vô hướng, dùng PNG.

![Trường điện](field.png)

## Đồ thị và chỉ tiêu bức xạ

Xuất **CST Farfield Source ASCII FFS 3.0** riêng từng kích thích. Chọn toàn cầu, θ từ 0 đến 180°, φ phủ đều 360°, đủ Re/Im Eθ, Eφ và các công suất Prad, Pacc, Pstim. Không dùng ảnh chụp hay một lát cắt dB thay cho FFS. Hỗ trợ nhiều tần số trong cùng tệp. UAD dùng hệ trục cục bộ của FFS, trục chính +Z. Cần đảm bảo hai tệp cùng hệ trục, chiều phân cực và chuẩn hóa.

- Chọn φ AZ cho mặt phẳng phương vị, mặc định 0° là XZ. EL dùng φ AZ + 90°. Với bo mạch đặt khác trục, xoay hệ tọa độ kết quả trong CST trước khi xuất. Phân cực Ludwig-3 ±45° tham chiếu +X. RHCP dùng (Eθ + jEφ)/√2, LHCP dùng dấu trừ, quy ước exp(jωt). Đối chiếu quy ước khi so với CST.
- D đỉnh chuẩn hóa theo tích phân công suất trên lưới cầu. Gain = D × Prad/Pacc. Realized gain = D × Prad/Pstim. Hiệu suất bức xạ và tổng tương ứng Prad/Pacc và Prad/Pstim. Công thức theo từng kích thích đã chuẩn hóa, không cộng nhiều cổng. AR dùng tỉ số tổng trên hiệu độ lớn hai thành phần tròn. Có chặn số học ở mức phân cực gần tuyến tính.
- Góc θ, φ là vị trí đỉnh tổng trên lưới. Các chỉ tiêu búp sóng dùng co-pol phía trước. HPBW nội suy hai điểm nửa công suất. Null là cực tiểu cục bộ gần nhất sau mức nửa công suất mỗi bên. FNBW là độ rộng giữa chúng. SLL là mức cực đại phụ cao nhất phía trước ngoài hai null, tương đối đỉnh chính. FBR là tỉ số theo hướng đỉnh và hướng đối diện trên lát AZ. XPD = co/cross theo dB tại 0° và ±60°. Squint là góc đỉnh AZ có dấu, downtilt bằng đối của góc đỉnh EL. Các góc đỉnh và null phụ thuộc bước lấy mẫu. Nên xuất bước θ nhỏ hơn dung sai cần đo, ví dụ 0,5° để kiểm tra ngưỡng 3°.
- **3D** dùng bán kính chuẩn hóa theo dải hiển thị dB. Hoạt ảnh 3D xoay góc nhìn. Với 2D hoặc Polar có nhiều tần số, hoạt ảnh chuyển qua từng monitor. Một monitor đơn sẽ chuyển sang xoay 3D. Đây là trực quan hóa dữ liệu có sẵn. Xuất MP4 dùng FFmpeg H.264 trong PATH hoặc gói imageio-ffmpeg. GIF dùng Pillow.

![Đồ thị 3D](radiation.png)

## Trạm gốc và đối chiếu

Mở FFS riêng P45 và M45 rồi mở Touchstone hoặc **S từ CST**. Lần nạp dữ liệu thật đầu tiên sẽ bỏ toàn bộ mẫu demo. Nếu đổi thiết kế thật, bấm Xóa dữ liệu trước để không kết hợp hai bộ đo. Với .cst cần Python API theo config/cst_config.yaml và kết quả S đã lưu. Chọn đơn vị gốc CST. Bộ đọc dùng ma trận S đầy đủ một mode, trở kháng chung, từ 2 đến 32 cổng. Hai cổng đầu phải tương ứng P45/M45. Nếu thứ tự khác, xuất lại mạng đúng hai cổng cần xét. Tệp FFS và ASCII đọc từ bản xuất, không truy cập trực tiếp cây trường 3D trong dự án.

Ngưỡng mẫu 3,6–4,0 GHz, S11 và S22 ≤ −15 dB, S21 ≤ −20 dB, gain đỉnh 8–9 dBi, AZ HPBW 60–65°, FBR và XPD tại 0° ≥ 20 dB, |squint| ≤ 3°. Sau khi thay ngưỡng bấm **Đánh giá**. Các dòng dùng nội suy tuyến tính S phức trong dải có dữ liệu. Hai phân cực dùng chung ba điều kiện mạng. PASS chỉ cho từng điểm đã kiểm tra. FAIL khi có chỉ tiêu trượt, N/A khi thiếu và chưa có lỗi khác, OUT khi ngoài dải. Dấu gạch ngang biểu thị chỉ tiêu chưa tính được. Không có kết luận liên tục giữa các tần số.

Bấm **Xuất CSV** để lấy tên cột đầy đủ. CSV tham chiếu phải có GHz, pol (45 hoặc −45) và ít nhất một cột chỉ tiêu tương ứng. Bảng đối chiếu cho phép xuất lại sai lệch. Các ví dụ và ảnh trong thư mục này được tạo từ dữ liệu tổng hợp. Chưa xác nhận sai số so với dự án CST 2024 thực.
