try:
    from tabulate import tabulate
except ImportError:
    tabulate = None


def display_records(attendance_book):
    print("--- BẢNG CHẤM CÔNG ---")
    if not attendance_book:
        print("Chưa có dữ liệu chấm công.")
        return

    rows = []
    for record in attendance_book:
        clock_in, clock_out = record['times']
        rows.append([
            record['id'],
            record['name'],
            clock_in or "",
            clock_out if clock_out is not None else "[Đang làm việc]"
        ])

    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    if tabulate is not None:
        print(tabulate(rows, headers=headers, tablefmt="plain", stralign="center"))
    else:
        print("[Lưu ý] Chưa cài module tabulate. Hiển thị đơn giản:")
        col_widths = [12, 24, 10, 16]
        header_row = " | ".join(h.center(w)
                                for h, w in zip(headers, col_widths))
        separator = "-" * len(header_row)
        print(header_row)
        print(separator)
        for row in rows:
            print(" | ".join(str(cell).center(w)
                  for cell, w in zip(row, col_widths)))
        print(separator)