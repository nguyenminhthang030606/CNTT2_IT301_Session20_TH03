from bisect import bisect_left


def make_catalog():
    """Có sẵn. Dữ liệu mẫu: list (giá, mã, tên) đã xếp theo (giá, mã)."""
    return [
        (2490000, "NK1007", "Nồi chiên không dầu"),
        (3990000, "NK1002", "Máy lọc không khí"),
        (3990000, "NK1005", "Lò vi sóng"),
        (6490000, "NK1001", "Máy giặt 8kg"),
        (8990000, "NK1004", "Tủ lạnh 300L"),
        (8990000, "NK1008", "Điều hòa 1HP"),
        (12990000, "NK1003", "Tivi 55 inch"),
        (24990000, "NK1006", "Laptop văn phòng"),
    ]


def money(value):
    """Có sẵn. 3990000 -> "3.990.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Giá là số nguyên từ 0 đến 200000000, cho phép dấu chấm ngăn cách (3.990.000); trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(t)


def in_range(catalog, low, high):
    if low > high:
        raise ValueError(f"Khoảng giá không hợp lệ: {money(low)} - {money(high)}")
    left = bisect_left(catalog, (low,))
    right = bisect_left(catalog, (high + 1,))
    return catalog[left:right]


def below(catalog, price):
    right = bisect_left(catalog, (price,))
    return catalog[:right]


def at_least(catalog, price):
    left = bisect_left(catalog, (price,))
    return catalog[left:]


def suggest(catalog, budget):
    idx = bisect_left(catalog, (budget + 1,))
    best_fit = catalog[idx - 1] if idx > 0 else None
    next_up = catalog[idx] if idx < len(catalog) else None
    return best_fit, next_up


def add_product(catalog, codes, price_text, code, name):
    price = check_price(price_text)

    if not isinstance(code, str):
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")
    clean_code = code.strip().upper()
    if len(clean_code) != 6 or not clean_code.startswith("NK") or not clean_code[2:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")

    if clean_code in codes:
        raise ValueError(f"Mã sản phẩm đã có: {clean_code}")

    if not isinstance(name, str):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")
    clean_name = name.strip()
    if not (1 <= len(clean_name) <= 40):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    item = (price, clean_code, clean_name)
    pos = bisect_left(catalog, item)
    catalog.insert(pos, item)
    codes.add(clean_code)
    return item, pos