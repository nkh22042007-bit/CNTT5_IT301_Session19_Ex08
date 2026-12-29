# PHÂN TÍCH LỖI – GHN Session 19 Ex08

## 1. Chạy tay mã hiện tại với t = 09:00

List giờ ban đầu: `["08:00", "08:30", "09:00", "09:00", "10:30"]`.

| Vòng | lo | hi | mid | times[mid] | ket_qua |
|---|---:|---:|---:|---|---:|
| 1 | 0 | 4 | 2 | 09:00 | 2 |
| 2 | 0 | 1 | 0 | 08:00 | 2 |
| 3 | 1 | 1 | 1 | 08:30 | 2 |

Hàm hiện tại trả **2**, nhưng đúng phải trả **4** (sau cả hai đơn 09:00).

## 2. Lỗi điều kiện và bisect-variant

Điều kiện `if times[mid] >= t:` cập nhật `ket_qua = mid`, nên chọn vị trí đầu tiên có giá trị bằng hoặc lớn hơn `t`. Đây là kiểu `bisect_left`, chèn trước các phần tử bằng. Quy tắc yêu cầu chèn sau các phần tử bằng, tức cần tìm vị trí đầu tiên **lớn hơn hẳn** `t`.

## 3. Chỉ sửa điều kiện, chạy tay GH106 lúc 09:00

Nếu chỉ đổi điều kiện thành `times[mid] > t` nhưng vẫn giữ `while lo < hi`:

| Vòng | lo | hi | mid | times[mid] | ket_qua | quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 4 | 2 | 09:00 | 5 | bằng nên `lo = 3` |
| 2 | 3 | 4 | 3 | 09:00 | 5 | bằng nên `lo = 4` |

Vòng lặp dừng khi `lo == hi == 4`, mà phần tử tại chỉ số 4 (`10:30`) chưa được xét. Hàm trả **5**, trong khi đúng là **4**. Lỗi thứ hai là `while lo < hi`; cần `while lo <= hi` để xét cả đoạn còn một phần tử.

## 4. Vì sao 07:30 vẫn xếp đúng?

07:30 nhỏ hơn tất cả phần tử, nên ngay vòng đầu `times[mid] > t` (hoặc `>= t` trong bản cũ) và cập nhật `ket_qua` về một chỉ số bên trái; tiếp tục tìm trái. Dù lỗi điều kiện và lỗi bỏ qua vòng cuối tồn tại, trường hợp này vẫn có thể cho kết quả 0 vì phần tử đầu được xác định làm biên chèn và đường tìm không cần xét phần tử bằng `t`.

## 5. Chạy tay bản đã sửa với t = 10:30

Trước lần đặt GH109, lịch gồm 8 đơn: `["07:30", "08:00", "08:30", "09:00", "09:00", "09:00", "10:30", "11:00"]` (GH106 đã thêm lúc 09:00 và GH108 lúc 11:00).

| Vòng | lo | hi | mid | times[mid] | ket_qua | quyết định |
|---|---:|---:|---:|---|---:|---|
| 1 | 0 | 7 | 3 | 09:00 | 8 | `09:00 <= 10:30`, lo = 4 |
| 2 | 4 | 7 | 5 | 09:00 | 8 | `09:00 <= 10:30`, lo = 6 |
| 3 | 6 | 7 | 6 | 10:30 | 8 | bằng, lo = 7 |
| 4 | 7 | 7 | 7 | 11:00 | 7 | lớn hơn, ket_qua = 7, hi = 6 |

Hàm trả **7**, tức chèn sau đơn 10:30 có sẵn (GH105) và trước đơn 11:00 (GH108).

## 6. Độ phức tạp của book

- `upper_position`: `O(log n)` thời gian.
- Dựng list `times = [s[0] for s in slots]`: `O(n)` thời gian và `O(n)` bộ nhớ phụ.
- `slots.insert(i, ...)`: `O(n)` thời gian dịch phần tử trong list.
- Tổng `book`: `O(n)` thời gian, `O(n)` bộ nhớ phụ do dựng list giờ.
- Có thể giảm chi phí dựng list giờ bằng cách lưu riêng một list `times` đồng bộ với `slots`, hoặc dùng cấu trúc dữ liệu giữ khóa giờ riêng; tuy nhiên chèn vào Python list vẫn có chi phí dịch phần tử `O(n)`.

## 7. Nếu đơn cùng giờ đặt sau được lấy trước

Đổi nhánh điều kiện để tìm vị trí đầu tiên `times[mid] >= t` (dùng `>=`), tức chèn trước các đơn cùng giờ; vẫn phải giữ `while lo <= hi` và cập nhật biên đúng.

## 8. Năm bộ dữ liệu thử

| Trường hợp | Lịch giờ | Giờ đặt | Vị trí mong đợi |
|---|---|---|---:|
| Lịch rỗng | `[]` | `09:00` | 0 |
| Giờ trùng | `["09:00", "09:00"]` | `09:00` | 2 |
| Sớm hơn mọi đơn | `["08:00", "09:00"]` | `07:30` | 0 |
| Muộn hơn mọi đơn | `["08:00", "09:00"]` | `11:00` | 2 |
| Trùng đơn cuối | `["08:00", "10:30"]` | `10:30` | 2 |

Các test trong `test_lich_lay_hang.py` kiểm tra lịch rỗng, giờ trùng, sớm/muộn hơn mọi đơn và chèn sau đơn cùng giờ.
