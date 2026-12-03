"""Chương trình menu kiểm tra voucher Lazada."""
from voucher import (
    make_vouchers, issue, total_value,
    find_duplicates_v1, find_duplicates_v2, benchmark,
)

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        selected = vouchers
    elif choice == "2":
        try:
            k = int(input("Số voucher: "))
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return

        # Lấy tối đa k voucher cuối, mới nhất trước.
        selected = vouchers[-k:][::-1]
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not vouchers:
        print("Lô voucher đang trống.")
        return

    for i, (code, value) in enumerate(selected, 1):
        print(f"{i}. {code} | {value}k")

    if choice == "1":
        print(
            f"Tổng: {len(vouchers)} voucher, "
            f"giá trị {total_value(vouchers)}k"
        )


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()

    if choice == "1":
        result = find_duplicates_v1(vouchers)
    elif choice == "2":
        result = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if result:
        print(
            "Mã trùng: "
            + ", ".join(
                f"{code} ({count} lần)" for code, count in result
            )
        )
    else:
        print("Không có mã trùng.")


def benchmark_menu():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous = None

    for n, ms_1, ms_2 in benchmark(SIZES):
        if previous is None:
            print(f"{n} | {ms_1:.3f} | {ms_2:.3f}")
        else:
            print(
                f"{n} | {ms_1:.3f} (x{ms_1 / previous[0]:.1f})"
                f" | {ms_2:.3f} (x{ms_2 / previous[1]:.1f})"
            )

        previous = (ms_1, ms_2)


def main():
    vouchers = make_vouchers()

    while True:
        try:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                view_menu(vouchers)
            elif choice == "2":
                code = input("Mã voucher: ")
                value = input("Giá trị (nghìn đồng): ")
                voucher = issue(vouchers, code, value)
                print(
                    f"Đã phát {voucher[0]} trị giá {voucher[1]}k. "
                    f"Lô có {len(vouchers)} voucher."
                )
            elif choice == "3":
                duplicate_menu(vouchers)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Đã khóa lô voucher. Tạm biệt!")
                break
            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nĐã khóa lô voucher. Tạm biệt!")
            break


if __name__ == "__main__":
    main()