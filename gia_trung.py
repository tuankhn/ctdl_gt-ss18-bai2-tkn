"""Phát hiện giá bị nhập trùng trong một lô hàng của người bán trên Lazada."""


def duplicated_prices_v1(prices):
    """Giải pháp 1: duyệt vét cạn tìm giá xuất hiện >= 2 lần và chèn tăng dần.

    Ý tưởng:
    - Với từng phần tử prices[i], kiểm tra xem đã xuất hiện trước i chưa để tránh
      xử lý lặp lại khi một giá trùng nhiều lần.
    - Nếu chưa, quét phía sau (j = i + 1 .. n - 1) để xem có bản sao nào không.
    - Nếu có, chèn prices[i] vào đúng vị trí tăng dần trong list kết quả.

    Độ phức tạp:
    - Thời gian: Tốt nhất O(n^2), Xấu nhất O(n^2).
    - Bộ nhớ phụ: O(1) ngoài list kết quả.
    """
    n = len(prices)
    result = []

    for i in range(n):
        current = prices[i]

        seen_before = False
        for k in range(i):
            if prices[k] == current:
                seen_before = True
                break
        if seen_before:
            continue

        is_duplicate = False
        for j in range(i + 1, n):
            if prices[j] == current:
                is_duplicate = True
                break

        if is_duplicate:
            pos = 0
            while pos < len(result) and result[pos] < current:
                pos += 1
            result.insert(pos, current)

    return result


def duplicated_prices_v2(prices):
    """Giải pháp 2: sao chép lô, sắp xếp chèn (Insertion Sort), rồi quét liền kề.

    Ý tưởng:
    - Tạo bản sao `data = prices[:]` để không sửa dữ liệu gốc.
    - Sắp xếp `data` tăng dần bằng Insertion Sort (đạt O(n) khi lô đã xếp).
    - Quét một lượt qua `data`, ghi nhận mỗi giá có cặp kề nhau bằng nhau đúng
      một lần (kiểm tra khác phần tử cuối của `result`).

    Độ phức tạp:
    - Thời gian: Tốt nhất O(n) (đã xếp), Trung bình/Xấu nhất O(n^2).
    - Bộ nhớ phụ: O(n) cho bản sao `data`.
    """
    data = prices[:]
    n = len(data)

    for i in range(1, n):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key

    result = []
    for i in range(n - 1):
        if data[i] == data[i + 1]:
            if len(result) == 0 or result[-1] != data[i]:
                result.append(data[i])

    return result


def report(prices):
    """Dòng báo cáo cho người bán, dùng giải pháp đã chọn (v2 - Insertion Sort).

    Độ phức tạp: theo duplicated_prices_v2 (tốt nhất O(n), xấu nhất O(n^2)).
    """
    dups = duplicated_prices_v2(prices)
    if len(dups) == 0:
        return "Không có giá trùng"
    parts = []
    for price in dups:
        parts.append(str(price))
    return "Giá bị trùng: " + ", ".join(parts)


if __name__ == "__main__":
    batch = [149, 99, 259, 99, 389, 149, 75, 99, 459]
    print(report(batch), "|", duplicated_prices_v1(batch), duplicated_prices_v2(batch))
    print(report([120, 80, 95]))
    print(report([]))
    print("Lô gốc:", batch)
