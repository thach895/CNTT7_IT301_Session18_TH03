"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def handle_view_by_criterion(shows):
    """Hiển thị menu tiêu chí 1-3 và in lịch đã sắp xếp."""
    print("1. Theo giờ chiếu")
    print("2. Nhiều ghế trống nhất")
    print("3. Theo tên phim")
    criterion_in = input("Chọn tiêu chí (1-3): ")
    try:
        ranked = sort_shows(shows, criterion_in)
        show_rows(ranked)
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_book(shows):
    """Nhận mã suất và số vé để đặt vé."""
    code_in = input("Mã suất: ")
    seats_in = input("Số vé: ")
    try:
        show_code, remaining = book(shows, code_in, seats_in)
        print(f"Đã đặt vé suất {show_code}, còn {remaining} ghế")
    except ValueError as err:
        print(f"Lỗi: {err}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            handle_view_by_criterion(shows)
        elif choice == "2":
            handle_book(shows)
        elif choice == "3":
            show_rows(still_open(shows))
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
