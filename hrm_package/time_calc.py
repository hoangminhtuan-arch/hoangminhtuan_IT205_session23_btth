import datetime


def evaluate_flex_time(attendance_book):
    print("--- ĐÁNH GIÁ VI PHẠM FLEX-TIME ---")
    if not attendance_book:
        print("Chưa có dữ liệu chấm công.")
        return

    flex_start = datetime.datetime.strptime("08:30", "%H:%M")
    flex_limit = datetime.datetime.strptime("10:00", "%H:%M")

    for record in attendance_book:
        clock_in_time, clock_out_time = record['times']
        if clock_in_time is None or clock_out_time is None:
            continue

        time_in = datetime.datetime.strptime(clock_in_time, "%H:%M")
        time_out = datetime.datetime.strptime(clock_out_time, "%H:%M")
        expected_end = time_in + datetime.timedelta(hours=9)

        if time_in > flex_limit:
            print(f"{record['id']} - Vi phạm: Đến muộn quá 90 phút")
        elif time_in > flex_start:
            if time_out != expected_end:
                print(
                    f"{record['id']} - Vi phạm: Giờ ra phải là {expected_end.strftime('%H:%M')} theo flex-time")
            else:
                print(f"{record['id']} - Hợp lệ flex-time")
        else:
            if time_out != expected_end:
                print(
                    f"{record['id']} - Vi phạm: Giờ ra phải là {expected_end.strftime('%H:%M')} theo giờ chuẩn")
            else:
                print(f"{record['id']} - Hợp lệ")