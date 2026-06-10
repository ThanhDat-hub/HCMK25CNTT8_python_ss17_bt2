import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {code} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"

    for product in product_list:
        try:
            code, name, price, rating = product.split("-")

            if not price.isdigit():
                print(f"Bỏ qua sản phẩm {code} do giá không hợp lệ")
                continue

            data = {
                "code": f"{code:<10}",
                "name": f"{name:<20}",
                "price": f"{int(price):,}",
                "rating": rating
            }

            print(template.format_map(data))

        except ValueError:
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")


def sort_products():
    def sort_key(product):
        try:
            parts = product.split("-")

            if len(parts) < 4:
                raise IndexError

            price = parts[2]
            rating = parts[3]

            if not price.isdigit():
                return (999999, 999999)

            return (-float(rating), int(price))

        except (IndexError, ValueError):
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")
            return (999999, 999999)

    product_list.sort(key=sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:\n")

    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product}")


def calculate_total_value():
    prices = []

    for product in product_list:
        try:
            parts = product.split("-")

            if len(parts) < 4:
                raise IndexError

            if parts[2].isdigit():
                prices.append(int(parts[2]))
            else:
                print(f"Bỏ qua sản phẩm {parts[0]} do giá không hợp lệ")

        except IndexError:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")

    total = functools.reduce(lambda x, y: x + y, prices, 0)

    return total


def display_total_value():
    total = calculate_total_value()

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")


def display_menu():
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


while True:
    display_menu()

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        display_labels()

    elif choice == "2":
        sort_products()

    elif choice == "3":
        display_total_value()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ.")