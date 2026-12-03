# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lô | Lựa chọn, k nguyên dương | Toàn bộ kèm tổng hoặc k voucher mới nhất trước | Lô rỗng: `Lô voucher đang trống.`; k sai: `Lỗi: Số voucher phải là số nguyên dương` |
| Phát thêm | Mã và giá trị dạng chuỗi | Voucher mới, số lượng lô; mã trùng vẫn được phát | Mã sai: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`; giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)`; lô giữ nguyên |
| Kiểm tra trùng | Chọn giải pháp 1 hoặc 2 | `Mã trùng: <mã> (<k> lần), ...`, mã tăng dần | Rỗng, một voucher hoặc không trùng: `Không có mã trùng.`; mỗi mã chỉ in một lần; lô giữ nguyên |
| Đo hiệu năng | Các cỡ 1000, 2000, 4000 | Bảng thời gian ms và tỷ lệ tăng | Dùng lô giả lập riêng |
| Thoát | Chọn 5 | `Đã khóa lô voucher. Tạm biệt!` | Kết thúc vòng lặp |

Menu phụ sai: `Lựa chọn không hợp lệ.`

Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

Tạo lô mẫu → in menu → đọc lựa chọn → thực hiện chức năng.
Dữ liệu sai thì báo lỗi, không thêm voucher. Lặp lại đến khi chọn 5.

Hàm nghiệp vụ trả dữ liệu hoặc phát sinh ValueError; main.py xử lý nhập và in.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

Duyệt từng mã; nếu chưa xét thì dò cả lô để đếm. Lưu mã có số lần > 1, cuối cùng sắp xếp kết quả.

Minh họa lô mẫu:
- LZ8K2Q1A: 3 lần.
- LZ3M9P0B: 2 lần.
- LZ7T4R2C, LZ1X5W6D: mỗi mã 1 lần.
- Những lần gặp lại mã đã xét được bỏ qua.

Mã giả:

```text
Với mỗi mã tại vị trí i:
    Nếu mã đã xuất hiện trước i: bỏ qua
    Đếm mã trong cả lô
    Nếu đếm > 1: thêm (mã, đếm)
Trả kết quả sắp xếp tăng dần
```

### Giải pháp 2

Sắp xếp bản sao các mã, rồi đếm những mã giống nhau liên tiếp.

Minh họa sau sắp xếp:
`LZ1X5W6D | LZ3M9P0B × 2 | LZ7T4R2C | LZ8K2Q1A × 3`

Mã giả:

```text
Tạo danh sách mã đã sắp xếp
Duyệt từng nhóm mã giống nhau
Nếu nhóm có hơn 1 mã: thêm (mã, số lượng)
Trả kết quả
```

Cả hai trả:
`[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`
và không đổi lô ban đầu.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²), tăng n gấp đôi mất khoảng 4 lần | O(n log n), nhanh hơn rõ rệt |
| Bộ nhớ phụ | O(d) chứa d mã trùng, tối đa O(n) | O(n) cho bản sao và kết quả |
| Độ dễ đọc | Dễ hiểu, dò và đếm trực tiếp | Dễ hiểu, sắp xếp rồi đếm nhóm |
| Dễ bảo trì | Đơn giản nhưng nhiều lần duyệt | Ngắn, dễ kiểm tra |
| Phù hợp lô 200.000 mã | Không phù hợp | Đạt kiểm tra dưới 2 giây |

Phiên bản Python, máy đo: Python 3.12.16, Linux x86_64,
môi trường chạy của trợ lý; timeit, number=1.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 45.823 | 0.130 |
| 2.000 | 188.826 (x4.1) | 0.269 (x2.1) |
| 4.000 | 753.662 (x4.0) | 0.631 (x2.3) |

Lựa chọn và lý do: chọn giải pháp 2 vì O(n log n), xử lý
200.000 voucher dưới 2 giây trong lần kiểm tra, không cần
dict/set và giữ nguyên dữ liệu đầu vào.

Kết quả kiểm tra: đạt 8/8 mục.