"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills, index=0):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: đã duyệt hết danh sách -> 0 điểm
    if index >= len(bills):
        return 0
    # Bước đệ quy: điểm hóa đơn hiện tại + tổng điểm phần còn lại
    return (bills[index] // 10000) + total_points(bills, index + 1)


def count_big(bills, threshold, index=0):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: đã duyệt hết danh sách -> 0 hóa đơn thỏa điều kiện
    if index >= len(bills):
        return 0
    # Bước đệ quy: 1 nếu đạt ngưỡng + kết quả đếm phần còn lại
    matched = 1 if bills[index] >= threshold else 0
    return matched + count_big(bills, threshold, index + 1)


def largest(bills, index=0):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở 1: danh sách rỗng hoặc vượt biên -> None
    if index >= len(bills):
        return None
    # Trường hợp cơ sở 2: phần tử cuối cùng chính là lớn nhất của đoạn còn lại
    if index == len(bills) - 1:
        return bills[index]
    # Bước đệ quy (phần ghép): so sánh phần tử hiện tại với giá trị lớn nhất của phần còn lại
    rest_max = largest(bills, index + 1)
    return bills[index] if bills[index] >= rest_max else rest_max


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(error_message)

    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)

    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"