# UAD 1.5.4 • Giao diện tiếng Việt

Giao diện tiếng Việt được bật sẵn. Bản này giữ cấu trúc dự án 1.5.3 và dùng lại môi trường Python cũ. Giải nén vào thư mục mới, giữ lại thư mục dự án, cơ sở dữ liệu và cấu hình CST riêng của bạn. Đường dẫn cài CST và Python API nằm trong config/cst_config.yaml.

## Cài mới trên Windows

Mở PowerShell trong thư mục chứa main.py rồi chạy

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest tests.test_vietnamese154 -v
.\.venv\Scripts\python.exe main.py
```

## Các lệnh thường dùng

| Công việc | Đường dẫn trong giao diện |
|---|---|
| Mở thiết kế anten | Thiết kế → Thư viện anten hoặc Ctrl+L |
| Tạo mảng | Thư viện anten → Mảng nâng cao |
| Ghép trở kháng | Thiết kế → Phối hợp trở kháng |
| Thiết kế bộ lọc LC | Thiết kế → Bộ lọc RF |
| Chuyển sang mạch RLC | Bộ lọc RF → Linh kiện nâng cao → Tạo mạch RLC |
| Mở thiết kế PCB | Bộ lọc RF → Vi dải → Mở microstrip.json |
| Tối ưu trong CST | Vi dải → Tối ưu CST • S11 / S21 |
| Kết nối CST | CST → Kiểm tra API → Kết nối CST |
| Đọc tài liệu PDF | Nghiên cứu → Mở PDF |
| Xuất báo cáo | Báo cáo → Báo cáo tự động |

![Trang chính](tong-quan.png)

## Kiểm tra tương thích

1. Mở thư viện bằng Ctrl+L. Gõ **vi dai chu nhat** hoặc **vi dải chữ nhật** rồi mở thiết kế. Tên gốc và mã mẫu vẫn dùng được.
2. Chọn **Đồng** trong danh sách kim loại. Khi tạo mô hình, mã vật liệu truyền đến CST vẫn là Copper. Kiểm tra tab VBA để đối chiếu.
3. Mở **Thiết kế → Bộ lọc RF → Vi dải**. Chọn mẫu trong assets/demo/microstrip152/Hairpin/microstrip.json. Giao diện hiện **Cộng hưởng chữ U**. Tệp thiết kế vẫn dùng mã Hairpin.
4. Mở **Tối ưu CST • S11 / S21**. Kiểm tra ngưỡng và giới hạn biến trước khi chạy. Chạy thật cần máy có CST và giấy phép bộ giải. Có thể dùng một lượt để kiểm tra kết nối trước.

![Thư viện anten](thu-vien.png)

| Tên trong hướng dẫn cũ | Tên trên màn hình |
|---|---|
| Hairpin | Cộng hưởng chữ U |
| Interdigital | Răng lược xen kẽ |
| Parallel Coupled | Ghép song song |
| Stepped Impedance LP | Thông thấp trở kháng bậc |
| Open Stub LP | Thông thấp nhánh hở |
| Open Stub Notch | Chặn dải nhánh hở |
| Short Stub | Nhánh ngắn mạch |

## Phạm vi ngôn ngữ

Từ điển nằm trong core/vi.txt. Khi cần bổ sung một nhãn, thêm cặp văn bản gốc và tiếng Việt ngăn cách bằng dấu | rồi khởi động lại. Không đổi từ khóa xử lý dữ liệu trong các mô-đun tính toán.

UAD giữ nguyên tên riêng, ký hiệu RF, đơn vị, tên tệp, khóa JSON, mã mẫu, lệnh VBA, nội dung PDF và dữ liệu kỹ thuật phục vụ trao đổi giữa các phần mềm. Hộp thoại hệ thống, CST, công cụ của thư viện ngoài, nhật ký chẩn đoán và một số lỗi phát sinh có thể hiển thị tiếng Anh. Hình chụp và tài liệu các phiên bản trước có thể dùng tên cũ.
