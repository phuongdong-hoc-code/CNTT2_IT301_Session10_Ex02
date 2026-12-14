class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: thêm ở tail, lấy ở head."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self.issued = 0

    def enqueue(self, value):
        """Thêm value vào cuối hàng."""
        new_node = Node(value)
        if self.tail is None:
            # Hàng đang rỗng: cả head và tail đều trỏ tới node mới
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail rồi cập nhật tail
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """Lấy và trả về phần tử đầu hàng; rỗng báo IndexError("hàng đợi rỗng"). Lấy phần tử cuối cùng thì tail về None."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        removed_node = self.head
        self.head = removed_node.next
        removed_node.next = None
        self._size -= 1
        # Nếu hàng đã hết phần tử thì đưa cả head và tail về None
        if self.head is None:
            self.tail = None
        return removed_node.value

    def peek(self):
        """Trả về phần tử đầu hàng, không lấy ra; rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def is_empty(self):
        """True nếu hàng đợi rỗng."""
        return self.head is None

    def size(self):
        """Số phần tử, không duyệt."""
        return self._size


def _is_valid_phone(phone):
    """Kiểm tra số điện thoại hợp lệ: đúng 10 chữ số và bắt đầu bằng 0."""
    return len(phone) == 10 and phone.startswith("0") and phone.isdigit()


def _is_phone_waiting(queue, phone):
    """Kiểm tra số điện thoại có đang nằm trong hàng chờ hiện tại hay không."""
    current = queue.head
    while current is not None:
        _, current_phone = current.value
        if current_phone == phone:
            return True
        current = current.next
    return False


def incoming(queue, phone_text):
    """Cuộc gọi đến từ số phone_text (bỏ khoảng trắng hai đầu; 10 chữ số, bắt đầu bằng 0; sai báo
    ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")). Số đang chờ thì báo ValueError("Số <số> đang trong hàng chờ").
    Mã "CG" + số lượt đã cấp (3 chữ số). Trả về cuộc gọi."""
    cleaned_phone = phone_text.strip()
    if not _is_valid_phone(cleaned_phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    if _is_phone_waiting(queue, cleaned_phone):
        raise ValueError(f"Số {cleaned_phone} đang trong hàng chờ")

    # Cấp mã tuần tự không dùng lại mã cũ (001, 002, ...)
    queue.issued += 1
    call_code = f"CG{queue.issued:03d}"
    call = (call_code, cleaned_phone)
    queue.enqueue(call)
    return call


def answer(queue):
    """Tổng đài viên nhận cuộc gọi đầu hàng; hàng trống báo ValueError("Không có cuộc gọi đang chờ"). Trả về cuộc gọi."""
    if queue.is_empty():
        raise ValueError("Không có cuộc gọi đang chờ")
    return queue.dequeue()


def make_queue():
    """Có sẵn. Hàng chờ mẫu 3 cuộc gọi."""
    queue = LinkedQueue()
    for phone in ["0901234567", "0912000111", "0388765432"]:
        incoming(queue, phone)
    return queue


def waiting(queue):
    """Có sẵn. List các cuộc gọi đang chờ, đầu hàng trước (chỉ để in)."""
    result, current = [], queue.head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result