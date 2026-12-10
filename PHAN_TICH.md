# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | Không có | Từng dòng `<MÃ> \| <STK> \| <tiền>` và `Tổng: <n> lệnh, <tổng>` | Bẫy 1 (rỗng): `Tổng: 0 lệnh, 0đ` |
| 2. Nhập lệnh | Tài khoản (`str`, 13 số), số tiền (`str`, `10.000..500.000.000`) | `Đã nhập <MÃ>: <tiền>. Còn <n> lệnh chờ.` | Bẫy 1 (nhập sau khi hết): tiếp tục cấp mã tăng dần (`LC0006`); Bẫy 4 (sai STK/tiền): `Lỗi: Số tài khoản phải gồm 13 chữ số` hoặc `Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| 3. Xử lý lệnh | `k` (`str`, nguyên dương) | Từng dòng `Đã xử lý <MÃ>: <tiền>` và `Còn <n> lệnh chờ.` | `k > size`: xử lý hết hiện có; Bẫy 4 (rỗng): `Lỗi: Không có lệnh chờ xử lý`; (`k <= 0` hoặc không nguyên): `Lỗi: Số lệnh phải là số nguyên dương` |
| 4. Đo so sánh | Không có | Bảng `n \| pop(0) (ms) \| remove_first (ms)` và `Bộ nhớ mỗi phần tử...` | Bẫy 2 & 3: chỉ đo phần lấy hết từ đầu, đo bộ nhớ bằng `sys.getsizeof` trên máy thật |
| 5. Thoát | Chọn `5` (hoặc số khác `1-5`) | `Agribank cảm ơn quý khách!` và dừng | Bẫy 4 (menu sai): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. Khởi tạo danh sách mẫu `line = make_line()` (4 lệnh).
2. Lặp `while True`: in menu chính, đọc lựa chọn `1-5`.
3. Xử lý từng chức năng (`1` duyệt từ `head` xem lệnh và tính tổng, `2` gọi `submit` bắt `ValueError`, `3` gọi `process` bắt `ValueError`, `4` chạy `bench_drain` và `memory_per_item`, `5` thoát).

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | `O(n)` (`pop(0)`) | `O(1)` (`remove_first`) | `list.pop(0)` phải dời toàn bộ phần tử còn lại sang trái; `remove_first` chỉ dịch con trỏ `head` |
| Lấy hết n phần tử | `O(n²)` | `O(n)` | `n` lần `pop(0)` dịch `(n-1)+...+1 = n(n-1)/2` lần; `n` lần `remove_first` tốn `n` bước |

Phiên bản Python, máy đo: Python 3.14.5, Windows

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 124.9 | 1.8 |
| 20.000 | 496.5 | 1.6 |
| 40.000 | 1846.1 | 4.2 |

- **Khi `n` gấp đôi:** `pop(0)` tăng xấp xỉ **~4 lần** (`124.9 -> 496.5 -> 1846.1 ms`, đúng tính chất `O(n²)`), còn `remove_first` tăng gần **tuyến tính ~2 lần** (`O(n)`).

## 4. Bộ nhớ
- Trên máy đo (Python 3.14.5, 64-bit): mỗi ô `list` tốn **`8` byte**, mỗi `Node` tốn **`136` byte** (`getsizeof(Node(0)) + getsizeof(Node(0).__dict__)`).
- **Vì sao `Node` tốn hơn:** Một ô `list` chỉ chứa đúng 1 con trỏ (8 byte), còn mỗi `Node` là một đối tượng Python riêng có phần header đối tượng, con trỏ `next` và từ điển thuộc tính `__dict__`.
- **Chênh lệch với 40.000 lệnh:** Mỗi lệnh chênh `136 - 8 = 128 byte`, nên 40.000 lệnh chênh `40.000 × 128 = 5.120.000 byte = 5.000 KiB` (~`4,88 MiB`).

## 5. Kết luận
- **Chọn danh sách liên kết đơn (`OrderLine`)** cho hệ thống lệnh chờ Agribank: chỉ tốn thêm khoảng ~`5.000 KiB` RAM cho 40.000 lệnh (rất nhỏ so với RAM máy chủ hiện nay) nhưng giảm thời gian xử lý hết 40.000 lệnh từ `1.846 ms` xuống còn `4,2 ms` (nhanh hơn hơn 400 lần) và giữ tốc độ `O(1)` ổn định cho mỗi lần lấy lệnh.
