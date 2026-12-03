"""Nghiệp vụ kiểm tra mã voucher phát trùng."""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50],
    ["LZ7T4R2C", 100], ["LZ3M9P0B", 20], ["LZ1X5W6D", 10],
    ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Kiểm tra dữ liệu rồi phát voucher; mã trùng vẫn được phát."""
    code = code_text.strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isalnum():
        raise ValueError(
            "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ"
        )

    try:
        value = int(value_text)
    except (ValueError, TypeError):
        raise ValueError(
            "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"
        ) from None

    if value not in VALUES:
        raise ValueError(
            "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"
        )

    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tổng giá trị lô, đơn vị nghìn đồng."""
    return sum(v[1] for v in vouchers)


def find_duplicates_v1(vouchers):
    """Dò và đếm từng mã, trả kết quả theo mã tăng dần."""
    result = []
    for i, voucher in enumerate(vouchers):
        code = voucher[0]

        # Bỏ qua mã đã xét ở phía trước.
        if any(vouchers[j][0] == code for j in range(i)):
            continue

        count = sum(1 for item in vouchers if item[0] == code)
        if count > 1:
            result.append((code, count))

    return sorted(result)


def find_duplicates_v2(vouchers):
    """Sắp xếp bản sao các mã rồi đếm từng nhóm giống nhau."""
    codes = sorted(v[0] for v in vouchers)
    result = []
    i = 0

    while i < len(codes):
        j = i + 1
        while j < len(codes) and codes[j] == codes[i]:
            j += 1

        if j - i > 1:
            result.append((codes[i], j - i))

        i = j

    return result


def benchmark(sizes, number=1):
    """Trả các bộ (n, thời gian v1, thời gian v2), đơn vị ms."""
    rows = []
    for n in sizes:
        vouchers = make_big_vouchers(n)

        ms_1 = timeit.timeit(
            lambda: find_duplicates_v1(vouchers), number=number
        ) * 1000 / number

        ms_2 = timeit.timeit(
            lambda: find_duplicates_v2(vouchers), number=number
        ) * 1000 / number

        rows.append((n, ms_1, ms_2))

    return rows