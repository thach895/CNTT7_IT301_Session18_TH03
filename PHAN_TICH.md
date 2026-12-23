# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Chọn `1`, sau đó chọn tiêu chí `1`, `2`, hoặc `3` (`str`) | In từng dòng `k. <mã> \| <giờ> \| P<phòng> \| <phim> \| <ghế> ghế` theo đúng tiêu chí; lịch `shows` gốc không đổi | Nhập khác `1`/`2`/`3`: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`; cùng giờ (`S02`, `S03` 09:15; `S06`, `S01` 19:30): phòng nhỏ trước; cùng 42 ghế (`S03`, `S06`, `S01`): giờ tăng rồi phòng tăng |
| 2. Đặt vé | Chọn `2`; `mã suất` (`str`, không phân biệt hoa/thường), `số vé` (`str` số nguyên `1..ghế trống`) | `Đã đặt vé suất <MÃ>, còn <n> ghế` | Không có mã suất: `Lỗi: Không có suất <MÃ>`; suất 0 ghế (`S04`): `Lỗi: Suất <MÃ> đã hết vé`; vé ngoài `[1, ghế trống]`/số thực/chữ/rỗng: `Lỗi: Số vé phải từ 1 đến <ghế trống>` (số ghế giữ nguyên) |
| 3. Xem suất còn vé | Chọn `3` (`str`) | Lọc các suất `ghế trống > 0` và in theo tiêu chí `1` (giờ tăng, cùng giờ phòng tăng) | Suất vừa hết vé (`S05`, `S06` về 0 ghế) không còn xuất hiện trong danh sách |
| 4. Thoát | Chọn `4` (`str`) | `Tạm biệt!` và kết thúc vòng lặp | Nhập khác `1..4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi quay lại menu |

## 2. Luồng chương trình

1. Khởi tạo `shows = make_shows()` gồm 6 suất `[mã, phim, giờ, phòng, ghế trống]` theo thứ tự lên lịch.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 4 chức năng và đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - `choice == "1"`: in menu phụ 3 tiêu chí, đọc `criterion_in`, gọi `sort_shows(shows, criterion_in)` trong `try/except ValueError`; hợp lệ thì in bằng `show_rows(...)`, lỗi thì in `Lỗi: <thông báo>`.
   - `choice == "2"`: đọc mã suất và số vé, gọi `book(shows, code_in, seats_in)` trong `try/except ValueError`; thành công in `Đã đặt vé suất ..., còn ... ghế`, lỗi in `Lỗi: <thông báo>`.
   - `choice == "3"`: gọi `still_open(shows)` để lọc suất còn vé xếp theo giờ/phòng rồi in bằng `show_rows(...)`.
   - `choice == "4"`: in `Tạm biệt!` và `break`.
   - Khác `1..4`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

### Khóa tuple và cách Python so sánh hai tuple
Mỗi suất `s = [mã, phim, giờ, phòng, ghế trống]` (`s[0]`..`s[4]`):
- **Tiêu chí 1 (giờ tăng, cùng giờ phòng tăng)**: `(s[2], s[3])`
- **Tiêu chí 2 (ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng)**: `(-s[4], s[2], s[3])`
- **Tiêu chí 3 (tên phim A-Z, cùng phim giờ tăng)**: `(s[1], s[2])`

**Cách Python so sánh hai tuple**: Python so sánh theo **thứ tự từ điển (lexicographical)**: so sánh từng cặp phần tử ở vị trí đầu tiên (`index 0`). Nếu khác nhau thì kết luận ngay theo phần tử đó; nếu bằng nhau mới xét tiếp phần tử kế tiếp (`index 1`, `index 2`, ...).

### Chạy tay tiêu chí 2 trên 6 suất mẫu
Tính khóa `(-s[4], s[2], s[3])` cho từng suất:
- `S01` (`Lật Mặt 8`, `19:30`, `P3`, `42`): `(-42, "19:30", 3)`
- `S02` (`Doraemon`, `09:15`, `P1`, `120`): `(-120, "09:15", 1)`
- `S03` (`Lật Mặt 8`, `09:15`, `P2`, `42`): `(-42, "09:15", 2)`
- `S04` (`Mai`, `21:50`, `P1`, `0`): `(0, "21:50", 1)`
- `S05` (`Doraemon`, `14:00`, `P2`, `80`): `(-80, "14:00", 2)`
- `S06` (`Mai`, `19:30`, `P1`, `42`): `(-42, "19:30", 1)`

Sắp xếp các khóa tăng dần:
`(-120, "09:15", 1)` < `(-80, "14:00", 2)` < `(-42, "09:15", 2)` < `(-42, "19:30", 1)` < `(-42, "19:30", 3)` < `(0, "21:50", 1)`.

Thứ tự kết quả: **`S02` -> `S05` -> `S03` -> `S06` -> `S01` -> `S04`**.

## 4. Vì sao reverse=True sai

Nếu dùng khóa `(s[4], s[2], s[3])` kèm `reverse=True`, Python sẽ **đảo ngược toàn bộ mọi thành phần của khóa**, tức là giảm dần theo ghế trống, đồng thời **giảm dần cả giờ chiếu lẫn số phòng** (giờ muộn đứng trước, phòng lớn đứng trước).

Với 3 suất cùng 42 ghế (`S03`, `S06`, `S01`):
- Khóa tăng dần bình thường: `S03 (42, "09:15", 2)` < `S06 (42, "19:30", 1)` < `S01 (42, "19:30", 3)`.
- Khi bật `reverse=True`, thứ tự bị đảo ngược thành **`S01` (`19:30`, P3) -> `S06` (`19:30`, P1) -> `S03` (`09:15`, P2)** (sai hoàn toàn cả giờ lẫn phòng so với yêu cầu `S03 -> S06 -> S01`).
- Đổi dấu `-s[4]` trên thành phần số ghế giúp chỉ đảo chiều riêng số ghế trống, giữ nguyên chiều tăng dần cho giờ và phòng.

## 5. Big-O, sorted và list.sort()

- **Big-O của `sort_shows`**:
  - **Thời gian**: **`O(n log n)`** (với `n` là số suất chiếu; `sorted` sử dụng Timsort). Với `n = 20.000`, `sorted` thực hiện chỉ tốn vài chục mili-giây, dễ dàng đạt ngưỡng dưới 2 giây.
  - **Bộ nhớ phụ**: **`O(n)`** để tạo list kết quả mới và mảng khóa/tạm của Timsort.
- **Vì sao `sorted()` trả list mới còn `list.sort()` trả `None`?**
  - `sorted(iterable, ...)` nhận bất kỳ iterable nào, không làm thay đổi dữ liệu gốc nên **tạo và trả về một list mới**.
  - `list.sort(...)` là phương thức thay đổi **trực tiếp tại chỗ (in-place)** trên chính list gọi nó; theo quy ước thiết kế của Python đối với các hàm biến đổi tại chỗ, nó trả về **`None`** để tránh lập trình viên nhầm lẫn tưởng rằng nó tạo ra list mới.
