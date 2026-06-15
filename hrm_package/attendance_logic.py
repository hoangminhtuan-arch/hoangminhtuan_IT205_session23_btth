import datetime


def _find_record_by_id(attendance_book, employee_id):
    employee_id = employee_id.strip().upper()
    for record in attendance_book:
        if record['id'] == employee_id:
            return record
    return None


def clock_in(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    if _find_record_by_id(attendance_book, employee_id) is not None:
        print(
            f"Mã nhân viên {employee_id} đã tồn tại. Vui lòng sử dụng mã khác.")
        return

    employee_name = input("Nhập tên nhân viên: ").strip()
    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()

    try:
        datetime.datetime.strptime(clock_in_time, "%H:%M")
    except ValueError:
        print("Sai định dạng giờ. Vui lòng nhập đúng chuẩn HH:MM.")
        return

    attendance_book.append({
        "id": employee_id,
        "name": employee_name,
        "times": (clock_in_time, None)
    })
    print(
        f"Thành công: Đã ghi nhận {employee_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    record = _find_record_by_id(attendance_book, employee_id)
    if record is None:
        print(f"Không tìm thấy nhân viên {employee_id}.")
        return

    clock_in_time, clock_out_time = record['times']
    if clock_out_time is not None:
        print(f"Nhân viên {employee_id} đã chấm công ra lúc {clock_out_time}.")
        return

    clock_out_input = input("Nhập giờ ra (HH:MM): ").strip()
    try:
        time_in = datetime.datetime.strptime(clock_in_time, "%H:%M")
        time_out = datetime.datetime.strptime(clock_out_input, "%H:%M")
    except ValueError:
        print("Sai định dạng giờ. Vui lòng nhập đúng chuẩn HH:MM.")
        return

    if time_out <= time_in:
        print("Giờ ra phải lớn hơn giờ vào.")
        return

    record['times'] = (clock_in_time, clock_out_input)
    print(
        f"Thành công: Đã ghi nhận {employee_id} chấm công ra lúc {clock_out_input}!")