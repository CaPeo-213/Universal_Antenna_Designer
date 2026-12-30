# UAD v1.5.1 · RF Filter Designer Pro

Giải nén vào thư mục mới. Với Python 3.9.13 x64 trên Windows, mở PowerShell tại thư mục có main.py. Bỏ qua hai dòng đầu nếu môi trường v1.5.0 đang hoạt động.

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python -m unittest tests.test_v151 tests.test_rlc151 -v
python main.py
```

## Từ bộ lọc lý tưởng đến sơ đồ có tổn hao

1. Chọn **Thiết kế → Bộ lọc RF…**. Chọn loại, dải, bậc và trở kháng hoặc mở filter.json trong assets/demo/v150. Nếu sửa tay, nhấn Áp dụng giá trị đã sửa.
2. Chọn **Linh kiện Pro…** ở góc dưới. Mỗi hàng là một linh kiện theo ký hiệu sơ đồ gốc. L dùng nH, C dùng pF. Với BP, L1 và C1 cùng thuộc nhánh thứ nhất. Bảng Pro độc lập với bảng gốc. Nhấn **Xuất Pro…** trước khi đóng để giữ thay đổi.
3. Để thử giá trị tiêu chuẩn, chọn E6, E12, E24, E48 hoặc E96 rồi nhấn **Làm tròn từ gốc**. Phần mềm chọn giá trị có sai số tuyệt đối nhỏ nhất qua các thập kỷ, khi bằng nhau ưu tiên giá trị thấp hơn. Chọn LC để khôi phục giá trị ban đầu. Cả hai thao tác thay bảng và đặt lại Q, SRF giả định. E-Series chỉ xác định trị số, không xác nhận mã đặt hàng, kích thước hay dung sai.
4. Để dùng dữ liệu tham chiếu, đặt **Lệch tối đa** rồi **Ghép thư viện**. Chức năng này tìm theo giá trị gốc, không qua bước E-Series. Nó chọn mẫu cùng loại gần nhất trong ngưỡng. Hàng không khớp trở về LC giả định. Đọc cảnh báo SRF vì ghép theo trị số không tối ưu đáp tuyến. Muốn chọn riêng từng hàng, mở cột Mẫu / mã tham chiếu.
5. Nhập Q hoặc ESR, f ref và SRF. Chọn chế độ Q hoặc ESR trước khi sửa cột tương ứng. Sau khi sửa, hàng chuyển thành Custom để tránh gán thông số mới cho mã gốc. Nhấn **Tính đáp tuyến**. Cột Δ % so sánh với giá trị gốc. Màu cam chỉ sai lệch trên 10%, độc lập với ngưỡng ghép. Ô SRF màu đỏ khi SRF không cao hơn biên trên dải làm việc. Màu vàng khi chỉ nằm trong miền quét mở rộng. Với HP, dùng đầu trên miền quét là 10 lần tần số cắt. Xem chi tiết bằng cách trỏ chuột vào ô hoặc dòng cảnh báo.
6. Tab **Điểm kiểm tra** liệt kê các biên và trung tâm hình học của BP hoặc tần số cắt của LP/HP. S21 gốc dùng mạch trước khi mở Pro. S21 chọn LC chỉ thay trị số. S21 và S11 có tổn hao tính cả ESR và ký sinh.

![Mở công cụ](entry.png)

![Ví dụ thông thấp với linh kiện tham chiếu](pro.png)

## Ví dụ kiểm tra

Trong cửa sổ Pro, chọn **Mở filter_pro.json…**. Dưới assets/filter151 có ba ví dụ đã tính với dung sai ±5% và 100 lượt. Chúng minh họa cách so sánh các mô hình. Không dùng làm BOM sản xuất khi chưa kiểm chứng.

| Thư mục | Mạch | Cách chọn |
|---|---|---|
| 2400-2485/LP | Thông thấp 2485 MHz | Ghép 10%, L1 và L3 bằng 3,3 nH, C2 bằng 2,7 pF |
| 925-960/HP | Thông cao 925 MHz | Ghép 10%, C1 và C3 bằng 3,3 pF, L2 bằng 4,7 nH |
| 3600-3800/BP | Thông dải 3600–3800 MHz | E24, Q và SRF giả định |

Ở ví dụ LP, S21 tại 2485 MHz lần lượt xấp xỉ −3,010 dB, −3,628 dB và −7,703 dB. Chênh lệch này gồm cả dịch tần do ký sinh và phản xạ. Không quy toàn bộ cho công suất tiêu tán. Có thể đổi C2 sang giá trị khác rồi so sánh. Dữ liệu là kết quả tính toán.

**Xuất Pro…** tạo thư mục FilterPro_* mới. filter_pro.json lưu cả các thông số từng hàng để mở lại. BOM_pro.csv ghi mã, đơn vị, giá trị gốc, giá trị chọn, Q, ESR, f ref, SRF, ký sinh và các nút nối. comparison.csv và comparison.png dùng để so sánh. filter_pro.s2p lưu S11, S21, S12, S22 ở dạng RI, MHz. filter_pro.cir dùng nguồn AC 2 V và hai đầu cùng Z₀. Điện áp ra tương ứng S21. SPICE quét tuyến tính, nên cần nội suy hoặc chọn cùng điểm khi đối chiếu với trục log. Ảnh được tạo khi xuất từ giao diện. Nút xuất ở cửa sổ gốc vẫn dùng mạch lý tưởng.

## Dữ liệu và giới hạn

- [Coilcraft 0402HP](https://www.coilcraft.com/en-us/products/rf/ceramic-core-chip-inductors/0402-%281005%29/0402hp/) cung cấp L danh định, Q điển hình tại 900 MHz và SRF điển hình. Mã dùng phần gốc của dòng sản phẩm.
- [KYOCERA AVX Accu-P MP](https://datasheets.kyocera-avx.com/AVX-Accu-P-Med-MP.pdf) cung cấp C danh định, ESR điển hình ở 900 MHz và SRF từ bảng 0402. ESR đã đổi mΩ sang Ω. Ký hiệu # và dấu gạch trong mã là trường lựa chọn của hãng. Kiểm tra lại mã đầy đủ, bao gồm dung sai, trước khi mua.
- **Nạp CSV…** thay thư viện trong phiên hiện tại. Dùng assets/filter151/catalog.csv làm mẫu UTF-8, dấu phẩy phân cột và dấu chấm thập phân. Các cột là kind,model,value,loss_mode,loss,ref_mhz,srf_mhz. kind là L hoặc C. loss_mode là Q hoặc ESR. loss là Q không đơn vị hoặc ESR theo Ω. Mỗi mã phải duy nhất. Sau khi nhập, chọn lại mã hoặc nhấn Ghép thư viện. Thông số đã chọn lưu trong JSON riêng, không sửa tệp thư viện gốc.
- LC và E-Series dùng giả định QL = 45, QC = 300 tại 900 MHz, SRF cuộn cảm 8000 MHz và tụ 10000 MHz. Đây là giá trị thử nghiệm do UAD đặt. Hãy thay bằng số liệu đúng của linh kiện khi có.
- Q trong bảng là hệ số chất lượng nối tiếp xấp xỉ. Với ω = 2π f ref, R = ωL/Q cho L, R = 1/(ωCQ) cho C. Khi nhập ESR, UAD tính ngược Q. L tính bằng H, C bằng F và f bằng Hz trong công thức. Mô hình giữ R cố định khi quét. Cuộn cảm là R nối tiếp L, song song Cp = L/(R² + (ωs L)²). Tụ là R, ESL và C nối tiếp với ESL = 1/(ωs² C). ωs = 2π SRF. Phần mềm suy ra ký sinh từ một điểm cộng hưởng và không khớp đầy đủ đường cong Q của hãng.
- Monte Carlo lấy mẫu độc lập phân bố đều trong khoảng dung sai chung cho từng L/C, giữ ESR, Cp, ESL không đổi, dùng seed 151. Chọn 0 để tắt hoặc tối đa 300 lượt. P05 và P95 là phân vị theo từng tần số, không phải các đường cực trị hoặc tỷ lệ đạt sản xuất.
- Cần đặc biệt thận trọng gần và trên SRF hoặc xa f ref. Mô hình không gồm pad, via, đường truyền, ghép tương hỗ, ảnh hưởng nhiệt, công suất hay cộng hưởng bậc cao. Kiểm tra lại bằng dữ liệu S-parameter của hãng, mô phỏng PCB và đo VNA trước khi chốt thiết kế.

## Chuyển giá trị thành mạch lọc RLC

Ở **Linh kiện Pro…**, chọn và sửa linh kiện, nhấn **Tính đáp tuyến → Tạo mạch RLC…**. Bảng mới lấy các trị số đang hiển thị trong Pro và chuyển chúng thành các nhánh tương đương. Mỗi dòng là một nhánh. Sơ đồ chỉ rõ nút vào và nút ra của mỗi nhánh, nút 0 là mass. Mắc nối tiếp sẽ dịch sang nút kế tiếp. Xuống mass sẽ rẽ từ nút hiện tại xuống 0. Hai hàng xuống mass liên tiếp nối song song với nhau.

![Bộ lọc RLC từ mẫu 2485 MHz](rlc.png)

- Với RL_CP, R là tổn hao nối tiếp cuộn cảm, L là điện cảm chính, C là điện dung ký sinh mắc song song với cả cụm RL.
- Với RC_LS, R là ESR của tụ, C là điện dung chính, L là điện cảm ký sinh mắc nối tiếp. Không mua thêm các linh kiện ký sinh này khi lắp linh kiện thực. Xem BOM_pro.csv để xác định các linh kiện vật lý của bộ lọc gốc.
- Mã R1, L1, C1 trên sơ đồ tương đương ứng với dòng 1, dù mã linh kiện gốc là L1 hay C1. Cột Mã nhánh và branches.csv giữ tham chiếu đến mẫu gốc. Mã nhánh cần bắt đầu bằng chữ cái ASCII, dài tối đa 16 ký tự, không trùng, chỉ gồm chữ cái ASCII, chữ số và gạch dưới.
- Sửa R (Ω), L (nH), C (pF) ngay trong bảng rồi nhấn **Dựng mạch và tính lại**. Chọn tab **Đáp tuyến RLC** để xem S11, S21. Khi sửa RLC, Q và SRF ban đầu không còn bị ép cố định. Bộ lọc mới là bản độc lập và không ghi đè bảng Pro.
- Nhấn **Mạch trống** nếu muốn nhập từ đầu. Chọn R, L hoặc C rồi nhấn **+ Nối tiếp** hoặc **+ Xuống mass** theo thứ tự từ IN sang OUT. Có thể kết hợp các mô hình với R, L, C rời, tối đa 36 dòng. Ví dụ thử L nối tiếp 3,3 nH, C xuống mass 2,7 pF, rồi L nối tiếp 3,3 nH. Đây là cách tạo bộ lọc thông thấp bậc 3 từ các trị số đã biết. Tần số quét và Z₀ lấy từ mẫu đang mở. Phần mềm cần biết cách mắc vì một danh sách RLC có thể tạo ra nhiều mạch khác nhau.
- Nhấn **Xuất mạch…** để lưu sơ đồ vector schematic.svg, netlist SPICE rlc.cir, rlc.s2p, branches.csv, response.csv, response.png và rlc.json. Chọn **Mở rlc.json…** để khôi phục. **Khôi phục từ Pro** nạp lại mạch lúc mở cửa sổ. Các chức năng này thay đổi bản đang chỉnh nên cần xuất trước khi đổi. Mỗi ví dụ Pro có thư mục RLC kèm sơ đồ, netlist và dữ liệu. Ảnh đồ thị được tạo thêm khi xuất từ giao diện.
- Đây là sơ đồ điện dạng thang, chưa tạo footprint, layout PCB hoặc mô hình CST 3D. Để đổi dải tần hoặc trở kháng cổng, đặt ở cửa sổ lọc gốc trước khi chuyển sang Pro.
