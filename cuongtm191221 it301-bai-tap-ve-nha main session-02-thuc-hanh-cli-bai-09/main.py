"""Chương trình menu dòng lệnh sổ đơn The Coffee House."""

from bao_cao_ca import (
    DRINKS,
    make_orders,
    report_fast,
    add_order,
    find_order,
    benchmark,
)

SIZES = (5000, 10000, 20000)


def show_menu():
    """In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    """Chức năng 1: Ghi đơn mới."""

    # Hiển thị thực đơn và số thứ tự từng món.
    for i in range(len(DRINKS)):
        print(f"{i + 1}. {DRINKS[i]}")

    # Nhận số thứ tự món.
    drink_text = input("Chọn món: ")

    # Nhận số lượng ly.
    cups_text = input("Số ly: ")

    try:
        # Gọi hàm nghiệp vụ để kiểm tra và thêm đơn.
        order = add_order(orders, drink_text, cups_text)

        # In thông tin đơn vừa tạo.
        print(f"Đã ghi {order[0]}: " f"{order[2]} ly {order[1]}.")

    except ValueError as error:
        # Nếu dữ liệu sai, in lỗi nhưng không dừng chương trình.
        print(f"Lỗi: {error}")


def report_menu(orders):
    """Chức năng 2: Báo cáo cuối ca."""

    # Gọi report_fast với top = 3.
    total, drink_count, best, best_cups, recent = report_fast(orders, 3)

    # Kiểm tra sổ có đơn hay không.
    if len(orders) == 0:
        print("Ca này chưa có đơn nào.")
        return

    # In tổng số ly và số món khác nhau.
    print(f"Tổng: {total} ly, {drink_count} món.")

    # In món bán chạy nhất.
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")

    # Nối các mã đơn bằng dấu phẩy.
    recent_text = ", ".join(recent)

    print(f"3 đơn gần nhất: {recent_text}")


def find_menu(orders):
    """Chức năng 3: Tra cứu đơn."""

    # Nhận mã đơn từ người dùng.
    code = input("Nhập mã đơn: ")

    # Tìm đơn bằng hàm nghiệp vụ.
    order = find_order(orders, code)

    if order is None:
        print("Không tìm thấy đơn.")
    else:
        print(f"{order[0]}: {order[2]} ly {order[1]}.")


def benchmark_menu():
    """Chức năng 4: So sánh thời gian hai phiên bản."""

    # Đo thời gian trên ba kích thước sổ đơn.
    results = benchmark(SIZES)

    print("n | bản cũ (ms) | bản mới (ms)")

    previous_old = None
    previous_new = None

    for n, old_ms, new_ms in results:

        # Dòng đầu tiên chưa có kết quả trước đó để so sánh.
        if previous_old is None:
            print(f"{n} | {old_ms:.1f} | {new_ms:.1f}")

        else:
            # Tính hệ số tăng thời gian so với lần đo trước.
            old_growth = old_ms / previous_old
            new_growth = new_ms / previous_new

            print(
                f"{n} | {old_ms:.1f} (x{old_growth:.1f}) "
                f"| {new_ms:.1f} (x{new_growth:.1f})"
            )

        # Lưu thời gian của lần đo hiện tại.
        previous_old = old_ms
        previous_new = new_ms


def main():
    """Vòng lặp menu chính."""

    # Tạo sổ đơn ban đầu từ dữ liệu mẫu.
    orders = make_orders()

    while True:
        # Mỗi vòng lặp đều hiển thị lại menu.
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Ghi đơn mới.
        if choice == "1":
            add_menu(orders)

        # Chức năng 2: Báo cáo cuối ca.
        elif choice == "2":
            report_menu(orders)

        # Chức năng 3: Tra cứu đơn.
        elif choice == "3":
            find_menu(orders)

        # Chức năng 4: Đo hiệu năng.
        elif choice == "4":
            benchmark_menu()

        # Chức năng 5: Thoát chương trình.
        elif choice == "5":
            print("Đã chốt ca. Hẹn gặp lại!")
            break

        # Xử lý mọi lựa chọn không hợp lệ.
        else:
            print("Lựa chọn không hợp lệ, " "vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
