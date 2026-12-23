"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    cleaned = text.strip() if isinstance(text, str) else ""
    if cleaned not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return cleaned


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    valid_criterion = check_criterion(criterion)
    key_funcs = {
        "1": lambda s: (s[2], s[3]),
        "2": lambda s: (-s[4], s[2], s[3]),
        "3": lambda s: (s[1], s[2]),
    }
    return sorted(shows, key=key_funcs[valid_criterion])


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    for show in shows:
        if show[0].strip().upper() == normalized_code:
            return show
    raise ValueError(f"Không có suất {normalized_code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    available = show[4]
    if available == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")

    err_msg = f"Số vé phải từ 1 đến {available}"
    if isinstance(seats_text, bool):
        raise ValueError(err_msg)
    raw = seats_text.strip() if isinstance(seats_text, str) else str(seats_text).strip()
    try:
        qty = int(raw)
    except ValueError:
        raise ValueError(err_msg)

    if qty < 1 or qty > available:
        raise ValueError(err_msg)

    show[4] = available - qty
    return (show[0], show[4])


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    open_shows = [s for s in shows if s[4] > 0]
    return sort_shows(open_shows, "1")
