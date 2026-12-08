"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    s = str(text).strip()
    if not s.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    val = int(s)
    if not (1000 <= val <= 10_000_000):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(val)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices or k <= 0:
        return ([], None)
    recent = prices[-k:]
    return (recent, sum(recent) // len(recent))


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None
    min_price = prices[0]
    min_idx = 1
    best_profit = 0
    best_buy = None
    best_sell = None
    for i in range(1, len(prices)):
        p = prices[i]
        profit = p - min_price
        if profit > best_profit:
            best_profit = profit
            best_buy = min_idx
            best_sell = i + 1
        elif p < min_price:
            min_price = p
            min_idx = i + 1
    if best_profit <= 0:
        return None
    return (best_buy, best_sell, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        prices = make_big_prices(n)
        total_sec = timeit.timeit(lambda: best_trade(prices), number=number)
        ms = (total_sec / number) * 1000
        results.append((n, ms, sys.getsizeof(prices)))
    return results
