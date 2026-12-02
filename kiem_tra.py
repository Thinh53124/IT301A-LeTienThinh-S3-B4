"""Tự kiểm tra bài làm. Chạy trong thư mục của bài: python kiem_tra.py

Các mục đầu kiểm tra hàm nghiệp vụ; mục cuối chạy main.py, tự gõ lần lượt các phím trong KEYS
(cuối tệp) và kiểm tra các dòng thông báo bắt buộc xuất hiện đúng thứ tự. Không sửa tệp này.
"""
import os as _os
import subprocess as _sp
import sys as _sys
import threading as _threading

def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì mục kiểm tra CHƯA ĐẠT với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]

def run_cli(seconds=10):
    """Chạy python main.py, tự gõ các phím trong KEYS (mỗi dòng một lần Enter); trả về toàn bộ chữ in ra."""
    keys = "\n".join(KEYS) + "\n"
    env = dict(_os.environ, PYTHONIOENCODING="utf-8")
    try:
        r = _sp.run([_sys.executable, "main.py"], input=keys, capture_output=True, text=True,
                    encoding="utf-8", timeout=seconds, env=env)
    except _sp.TimeoutExpired:
        raise AssertionError("main.py không dừng: kiểm tra chức năng Thoát và vòng lặp menu")
    if "NotImplementedError" in r.stderr:
        raise NotImplementedError
    assert "Traceback" not in r.stderr, "main.py dừng vì lỗi: " + r.stderr.strip().split("\n")[-1]
    return r.stdout

def appear_in_order(out, lines):
    """Mỗi dòng trong lines phải xuất hiện trong out, theo đúng thứ tự."""
    pos = 0
    for line in lines:
        k = out.find(line, pos)
        assert k >= 0, f'không thấy "{line}" (hoặc xuất hiện sai thứ tự)'
        pos = k + len(line)

import inspect
import doanh_so
from doanh_so import make_staff, find_staff, add_sales, remove_staff, ranking, best_and_worst, count_kpi, average_sales

def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo lỗi "{message}"')

def codes(rows):
    return [s[0] for s in rows]

def check_find_update():
    staff = make_staff()
    assert find_staff(staff, " nv04 ")[1] == "Phạm Quỳnh" and find_staff(staff, "NV09") is None, "find_staff sai"
    assert add_sales(staff, "nv05", "25")[2] == 85, "NV05 60 triệu cộng 25 phải ra 85"
    raises("Không có nhân viên NV09", lambda: add_sales(staff, "nv09", "10"))
    for bad in ["0", "-5", "2.5", "x"]:
        raises("Doanh số phải là số nguyên dương", lambda: add_sales(staff, "NV01", bad))
    assert staff[0][2] == 120, "doanh số sai không được làm đổi bảng"

def check_remove():
    staff = make_staff()
    assert remove_staff(staff, "nv03")[0] == "NV03" and codes(staff) == ["NV01", "NV02", "NV04", "NV05"], "xóa NV03 sai"
    raises("Không có nhân viên NV03", lambda: remove_staff(staff, "NV03"))

def check_ranking():
    staff = make_staff()
    assert codes(ranking(staff)) == ["NV03", "NV01", "NV02", "NV04", "NV05"], f"xếp hạng ra {codes(ranking(staff))}"
    assert codes(staff) == ["NV01", "NV02", "NV03", "NV04", "NV05"], "xếp hạng làm đổi thứ tự bảng"

def check_best_worst():
    best, worst = best_and_worst(make_staff())