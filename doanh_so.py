"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""
SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]

def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]

def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"

def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)

def find_staff(staff, code):
    """Tìm mã không phân biệt hoa thường, bỏ khoảng trắng; không thấy trả None."""
    normalized_code = code.strip().upper()
    for employee in staff:
        if employee[0].upper() == normalized_code:
            return employee
    return None

def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới; dữ liệu sai không làm thay đổi bảng."""
    employee = find_staff(staff, code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")

    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    employee[2] += amount
    return employee

def remove_staff(staff, code):
    """Xóa nhân viên theo mã và trả về bản ghi đã xóa."""
    employee = find_staff(staff, code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    staff.remove(employee)
    return employee

def ranking(staff):
    """Trả về list mới giảm dần; sorted ổn định nên giữ thứ tự khi bằng điểm."""
    return sorted(staff, key=lambda employee: employee[2], reverse=True)

def best_and_worst(staff):
    """Tìm đồng thời cao nhất/thấp nhất trong một lượt; hòa điểm lấy người trước."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]
    for employee in staff[1:]:
        if employee[2] > best[2]:
            best = employee
        if employee[2] < worst[2]:
            worst = employee
    return best, worst

def count_kpi(staff, threshold_text):
    """Đếm nhân viên có doanh số >= ngưỡng KPI."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    return sum(1 for employee in staff if employee[2] >= threshold)

def average_sales(staff):
    """Trả doanh số trung bình; bảng rỗng trả None."""
    if not staff:
        return None
    return sum(employee[2] for employee in staff) / len(staff)
