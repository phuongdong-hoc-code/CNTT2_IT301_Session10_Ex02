from tong_dai import make_queue, incoming, answer, waiting

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")

def handle_view_queue(queue):
    """Chức năng 1: Xem danh sách cuộc gọi đang chờ và tổng số."""
    calls = waiting(queue)
    for index, (code, phone) in enumerate(calls, start=1):
        print(f"{index}. {code} | {phone}")
    print(f"Đang chờ: {queue.size()} cuộc gọi")


def handle_incoming_call(queue):
    """Chức năng 2: Nhập số điện thoại và xếp cuộc gọi mới vào hàng chờ."""
    phone_text = input("Số điện thoại: ")
    try:
        code, phone = incoming(queue, phone_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã xếp {code} ({phone}), vị trí {queue.size()}.")


def handle_answer_call(queue):
    """Chức năng 3: Tổng đài viên nhận cuộc gọi đầu hàng."""
    try:
        code, phone = answer(queue)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đang nghe {code} ({phone}).")


def handle_peek_next_call(queue):
    """Chức năng 4: Xem cuộc gọi tiếp theo mà không lấy ra khỏi hàng."""
    try:
        code, phone = queue.peek()
    except IndexError:
        print("Không có cuộc gọi đang chờ.")
        return
    print(f"Tiếp theo: {code} ({phone})")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_queue(queue)
        elif choice == "2":
            handle_incoming_call(queue)
        elif choice == "3":
            handle_answer_call(queue)
        elif choice == "4":
            handle_peek_next_call(queue)
        elif choice == "5":
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()