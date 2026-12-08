"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            text = input("Nhập giá đóng cửa: ")
            try:
                n = add_price(prices, text)
                print(f"Đã thêm phiên {n}.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "2":
            k_text = input("Nhập số phiên gần nhất: ").strip()
            if not k_text.isdigit() or int(k_text) <= 0:
                print("Lỗi: Số phiên phải là số nguyên dương")
            else:
                recent, avg = recent_average(prices, int(k_text))
                if not recent:
                    print("Chưa có dữ liệu giá.")
                else:
                    print(", ".join(money(p) for p in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(avg)}")
        elif choice == "3":
            res = best_trade(prices)
            if res is None:
                print("Không có thời điểm nào có lãi.")
            else:
                buy, sell, profit = res
                print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(profit)} mỗi cổ phiếu.")
        elif choice == "4":
            for n, ms, b in benchmark(SIZES):
                print(f"n={n}: {ms:.2f} ms, {b} bytes")
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
