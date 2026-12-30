"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    clean = str(text).strip()
    if clean not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return clean


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    mode = check_criterion(criterion)
    if mode == "1":
        key_fn = lambda s: (s[2], s[3])
    elif mode == "2":
        key_fn = lambda s: (-s[4], s[2], s[3])
    else:
        key_fn = lambda s: (s[1], s[2])
    return sorted(shows, key=key_fn)


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    clean_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == clean_code:
            return show
    raise ValueError(f"Không có suất {clean_code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    show_code = show[0]
    available = show[4]
    if available == 0:
        raise ValueError(f"Suất {show_code} đã hết vé")

    clean_seats = str(seats_text).strip()
    try:
        qty = int(clean_seats)
    except ValueError:
        raise ValueError(f"Số vé phải từ 1 đến {available}")
    if not (1 <= qty <= available):
        raise ValueError(f"Số vé phải từ 1 đến {available}")

    show[4] = available - qty
    return show_code, show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    available_shows = [s for s in shows if s[4] > 0]
    return sort_shows(available_shows, "1")
