"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re


GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    if not isinstance(text, str):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    match = re.fullmatch(r"([1-9]|[1-3]\d|40)([A-F])", text.strip(), re.IGNORECASE)
    if match is None:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return int(match.group(1)), match.group(2).upper()


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    if not isinstance(name, str):
        raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")

    normalized_name = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if normalized_name == group.casefold():
            return rank

    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    if not isinstance(ticket, str):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    normalized_ticket = ticket.strip().upper()
    if re.fullmatch(r"VJ\d{4}", normalized_ticket) is None:
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == normalized_ticket:
            raise ValueError(f"Hành khách đã check-in: {normalized_ticket}")

    normalized_group = GROUPS[group_rank(group)]
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([normalized_ticket, normalized_group, normalized_seat])
    return normalized_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    ordered = [passenger[:] for passenger in passengers]

    def passenger_key(passenger):
        row, letter = parse_seat(passenger[2])
        return group_rank(passenger[1]), -row, letter

    for index in range(1, len(ordered)):
        current = ordered[index]
        current_key = passenger_key(current)
        position = index
        while position > 0 and current_key < passenger_key(ordered[position - 1]):
            ordered[position] = ordered[position - 1]
            position -= 1
        ordered[position] = current

    return ordered


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    try:
        count = int(k_text)
    except (TypeError, ValueError):
        count = 0

    if count < 1 or count > len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")

    ordered = boarding_order(passengers)
    selected = ordered[:count]
    selected_tickets = [passenger[0] for passenger in selected]
    selected_set = set(selected_tickets)
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in selected_set
    ]
    return selected_tickets
