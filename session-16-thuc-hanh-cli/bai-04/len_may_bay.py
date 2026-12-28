"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    clean = str(text).strip().upper()
    if len(clean) < 2 or len(clean) > 3:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_str = clean[:-1]
    letter = clean[-1]
    if not row_str.isdigit() or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_str)
    if not (1 <= row <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    clean = str(name).strip().lower()
    for idx, grp in enumerate(GROUPS):
        if grp.lower() == clean:
            return idx
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = str(ticket).strip().upper()
    if len(clean_ticket) != 6 or not clean_ticket.startswith("VJ") or not clean_ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for p in passengers:
        if p[0].upper() == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    rank = group_rank(group)
    std_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    std_seat = f"{row}{letter}"
    for p in passengers:
        if p[2].upper() == std_seat:
            raise ValueError(f"Ghế {std_seat} đã có người")

    passengers.append([clean_ticket, std_group, std_seat])
    return clean_ticket


def _boarding_key(passenger):
    """Khóa so sánh 3 tiêu chí: (hạng nhóm tăng, -hàng để giảm dần, chữ ghế tăng)."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [p.copy() for p in passengers]
    n = len(result)
    for i in range(1, n):
        current = result[i]
        current_key = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    if n == 0:
        raise ValueError("Không còn khách chờ")

    clean_k = str(k_text).strip()
    try:
        k = int(clean_k)
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    if not (1 <= k <= n):
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    invited = ordered[:k]
    invited_codes = [p[0] for p in invited]
    invited_set = set(invited_codes)

    passengers[:] = [p for p in passengers if p[0] not in invited_set]
    return invited_codes
