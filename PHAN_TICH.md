# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Lựa chọn `1` (`str`) | Danh sách `<stt>. <mã> \| <số>` và dòng `Đang chờ: <n> cuộc gọi` | Khi hàng rỗng: chỉ in `Đang chờ: 0 cuộc gọi` |
| 2. Có cuộc gọi đến | Lựa chọn `2` (`str`), số điện thoại (`str`) | `Đã xếp <mã> (<số>), vị trí <vị_trí>.` | - Sai định dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- SĐT đang chờ: `Lỗi: Số <số> đang trong hàng chờ`<br>- SĐT đã nghe xong gọi lại: hợp lệ, cấp mã mới tiếp theo |
| 3. Nhận cuộc gọi | Lựa chọn `3` (`str`) | `Đang nghe <mã> (<số>).` | - Hàng trống: `Lỗi: Không có cuộc gọi đang chờ`<br>- Lấy phần tử cuối: đưa cả `head` và `tail` về `None` |
| 4. Xem cuộc gọi tiếp theo | Lựa chọn `4` (`str`) | `Tiếp theo: <mã> (<số>)` (không xóa, gọi nhiều lần giữ nguyên kết quả và sĩ số) | - Hàng trống: `Không có cuộc gọi đang chờ.` |
| 5. Thoát | Lựa chọn `5` (`str`) | `Tổng đài kết thúc ca trực. Tạm biệt!` và thoát vòng lặp | - Nhập sai menu (khác `1`..`5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (tiếp tục vòng lặp) |

## 2. Luồng chương trình

1. Khởi tạo `queue = make_queue()` với 3 cuộc gọi mẫu (`CG001`, `CG002`, `CG003`) và `issued = 3`.
2. Lặp vô hạn cho đến khi chọn `5`:
   - Gọi `show_menu()` để in menu chính.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `waiting(queue)`, in từng dòng theo thứ tự từ `1` đến `n` và in `Đang chờ: <queue.size()> cuộc gọi`.
   - Nếu `choice == "2"`: đọc `phone_text`, gọi `incoming(queue, phone_text)`. Nếu bắt `ValueError as err`, in `Lỗi: {err}`; ngược lại in `Đã xếp {code} ({phone}), vị trí {queue.size()}.`.
   - Nếu `choice == "3"`: gọi `answer(queue)`. Nếu bắt `ValueError as err`, in `Lỗi: {err}`; ngược lại in `Đang nghe {code} ({phone}).`.
   - Nếu `choice == "4"`: thử `queue.peek()`. Nếu bắt `IndexError`, in `Không có cuộc gọi đang chờ.`; ngược lại in `Tiếp theo: {code} ({phone})`.
   - Nếu `choice == "5"`: in `Tổng đài kết thúc ca trực. Tạm biệt!` và `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ head, tail

Giả sử bắt đầu với hàng chờ mẫu 3 cuộc gọi (`issued = 3`):

- **Trạng thái ban đầu (3 cuộc gọi):**
  - `head -> [CG001] -> [CG002] -> [CG003] -> None`
  - `tail -> [CG003]` (`_size = 3`)

- **Lần 1 nhận cuộc gọi (`dequeue` lấy `CG001`):**
  - `head -> [CG002] -> [CG003] -> None`
  - `tail -> [CG003]` (`_size = 2`)

- **Lần 2 nhận cuộc gọi (`dequeue` lấy `CG002`):**
  - `head -> [CG003] -> None`
  - `tail -> [CG003]` (`_size = 1`)

- **Lần 3 nhận cuộc gọi (`dequeue` lấy `CG003` — phần tử cuối cùng):**
  - `head -> None`
  - `tail -> None` (`_size = 0`)

- **Có cuộc gọi mới (`incoming` thêm `CG004` khi hàng đang rỗng):**
  - `head -> [CG004] -> None`
  - `tail -> [CG004]` (`_size = 1`, `issued = 4`)

## 4. Big-O và so với list

- **Vì sao hàng đợi cần cả `head` và `tail`:**
  - Hàng đợi FIFO thêm phần tử ở cuối (`enqueue`) và lấy phần tử ở đầu (`dequeue`).
  - Có `head` giúp truy cập và xóa đầu hàng trực tiếp trong $O(1)$ mà không cần duyệt từ đầu.
  - Có `tail` giúp nối node mới vào cuối danh sách liên kết đơn ngay lập tức trong $O(1)$ thay vì phải duyệt từ `head` đến cuối mất $O(n)$.

- **Độ phức tạp Big-O các phương thức của `LinkedQueue`:**
  - `enqueue(value)`: **O(1)** thời gian, **O(1)** không gian phụ.
  - `dequeue()`: **O(1)** thời gian, **O(1)** không gian phụ.
  - `peek()`: **O(1)** thời gian, **O(1)** không gian phụ.
  - `is_empty()`: **O(1)** thời gian, **O(1)** không gian phụ.
  - `size()`: **O(1)** thời gian, **O(1)** không gian phụ (nhờ lưu biến `_size`).

- **Vì sao `list.pop(0)` không phù hợp khi hàng chờ dài:**
  - Python `list` là mảng liên tiếp; thao tác `pop(0)` xóa phần tử ở chỉ số `0` và phải dịch chuyển toàn bộ `n - 1` phần tử còn lại sang trái 1 vị trí, tốn **O(n)** cho mỗi lần lấy.
  - Khi hàng chờ dài hoặc lấy liên tục `n` cuộc gọi đến khi rỗng, tổng chi phí lên tới **O(n²)**, gây chậm rõ rệt ở giờ cao điểm.