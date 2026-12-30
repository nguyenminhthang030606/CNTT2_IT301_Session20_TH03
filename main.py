from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    sub_choice = input("Chọn cách lọc (1-4): ").strip()

    if sub_choice == "4":
        return

    try:
        if sub_choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))
        elif sub_choice == "2":
            price = check_price(input("Dưới mức giá: "))
            show_rows(below(catalog, price))
        elif sub_choice == "3":
            price = check_price(input("Từ mức giá: "))
            show_rows(at_least(catalog, price))
        else:
            print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
    except ValueError as err:
        print(f"Lỗi: {err}")


def main():
    catalog = make_catalog()
    codes = {code for _, code, _ in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                best_fit, next_up = suggest(catalog, budget)
                if best_fit is not None:
                    p, c, n = best_fit
                    print(f"Vừa túi tiền nhất: {c} | {n} | {money(p)}")
                else:
                    print("Vừa túi tiền nhất: không có")

                if next_up is not None:
                    p, c, n = next_up
                    print(f"Rẻ nhất vượt ngân sách: {c} | {n} | {money(p)}")
                else:
                    print("Rẻ nhất vượt ngân sách: không có")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            price_text = input("Giá sản phẩm: ")
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            try:
                item, pos = add_product(catalog, codes, price_text, code, name)
                print(f"Đã thêm {item[1]} ở vị trí {pos + 1}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()