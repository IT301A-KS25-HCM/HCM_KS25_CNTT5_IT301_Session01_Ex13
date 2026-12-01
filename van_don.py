"""Kiểm tra mã vận đơn trùng trước khi in nhãn giao hàng trên Shopee."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã vận đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def has_duplicate_v1(codes):
    """Giải pháp thứ nhất của bạn. Trả về True nếu có hai mã trùng nhau sau khi chuẩn hóa (xem đề, mục 2.1).

    Ý tưởng: so từng cặp (i, j) với i < j; gặp cặp trùng thì dừng ngay.
    Thời gian: O(n^2) (trường hợp xấu nhất n(n-1)/2 lần so sánh).
    Bộ nhớ phụ: O(1) (chỉ vài biến, không tạo list; không sửa codes).
    """
    n = len(codes)
    for i in range(n):
        current = normalize_code(codes[i])      # chuẩn hóa mã i một lần cho cả vòng trong
        for j in range(i + 1, n):               # chỉ so với các mã đứng SAU i: mỗi cặp so đúng một lần
            if current == normalize_code(codes[j]):
                return True
    return False


def has_duplicate_v2(codes):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1.

    Ý tưởng: tạo bản sao đã chuẩn hóa rồi sắp xếp; sau khi sắp xếp, các mã trùng
    đứng cạnh nhau nên chỉ cần so mỗi mã với mã ngay sau nó.
    Thời gian: O(n log n) (chuẩn hóa O(n) + sắp xếp O(n log n) + duyệt O(n)).
    Bộ nhớ phụ: O(n) (list bản sao đã sắp xếp; list codes gốc giữ nguyên).
    """
    # sorted() trả về list MỚI, không dùng codes.sort() vì máy in còn cần thứ tự gốc.
    sorted_codes = sorted(normalize_code(code) for code in codes)
    for index in range(len(sorted_codes) - 1):  # lô rỗng hoặc 1 mã: vòng lặp không chạy
        if sorted_codes[index] == sorted_codes[index + 1]:
            return True
    return False


def print_check_message(codes):
    """Trả về thông báo trước khi in, dùng giải pháp bạn chọn ở phần phân tích (xem đề, mục 2.2).

    Dùng giải pháp 2 (sắp xếp): O(n log n), lô 100.000 mã chạy dưới 1 giây;
    giải pháp 1 cần khoảng 5 tỉ lần so sánh, không đạt 3 giây.
    """
    if not codes:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."


if __name__ == "__main__":
    batch = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    print("Lô 5 vận đơn:", has_duplicate_v1(batch), has_duplicate_v2(batch), "|", print_check_message(batch))
    typed = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    print("Lô nhập tay:", has_duplicate_v1(typed), has_duplicate_v2(typed), "|", print_check_message(typed))
    ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    print("Trùng ở hai đầu:", has_duplicate_v1(ends), has_duplicate_v2(ends))
    print("Lô sau khi kiểm tra:", ends)
    print("Lô 1 vận đơn:", print_check_message(["SPX0001"]))
    print("Lô rỗng:", print_check_message([]))
