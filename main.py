"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            current = line.head
            while current is not None:
                code, account, amount = current.value
                print(f"{code} | {account} | {money(amount)}")
                current = current.next
            print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")
        elif choice == "2":
            account_text = input("Tài khoản nhận: ")
            amount_text = input("Số tiền: ")
            try:
                code, _, amount = submit(line, account_text, amount_text)
                print(f"Đã nhập {code}: {money(amount)}. Còn {line.size} lệnh chờ.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            k_text = input("Số lệnh xử lý: ")
            try:
                done = process(line, k_text)
                for code, _, amount in done:
                    print(f"Đã xử lý {code}: {money(amount)}")
                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            rows = bench_drain(SIZES)
            print("n | pop(0) (ms) | remove_first (ms)")
            for n, t_list, t_link in rows:
                print(f"{n} | {t_list:.1f} | {t_link:.1f}")
            slot_bytes, node_bytes = memory_per_item()
            print(f"Bộ nhớ mỗi phần tử: list {slot_bytes:.0f} byte, node {node_bytes} byte")
        elif choice == "5":
            print("Agribank cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
