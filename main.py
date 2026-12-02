"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (
    make_staff, format_staff, add_sales, remove_staff, ranking,
    best_and_worst, count_kpi, average_sales,
)

EMPTY = "Chưa có nhân viên nào."

def show_menu():
    """In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")

def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, employee in enumerate(rows, start=1):
        print(f"{index}. {format_staff(employee)}")

def view_menu(staff):
    """Menu phụ xem bảng theo thứ tự gốc hoặc xếp hạng."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")

def update_menu(staff):
    """Menu phụ cộng doanh số hoặc xóa nhân viên."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        code = input("Mã nhân viên: ")
        amount_text = input("Doanh số đơn mới (triệu): ")
        try:
            employee = add_sales(staff, code, amount_text)
            print(f"Đã cập nhật: {format_staff(employee)}")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        code = input("Mã nhân viên: ")
        try:
            employee = remove_staff(staff, code)
            print(f"Đã xóa {employee[0]} - {employee[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")

def stats_menu(staff):
    """Menu phụ đếm KPI hoặc tính doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            count = count_kpi(staff, threshold_text)
            threshold = int(threshold_text.strip())
            print(f"Đạt KPI {threshold} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f} triệu.".replace(".", ",", 1))
    else:
        print("Lựa chọn không hợp lệ.")

def main():
    staff = make_staff()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            if not staff:
                print(EMPTY)
            else:
                best, worst = best_and_worst(staff)
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()