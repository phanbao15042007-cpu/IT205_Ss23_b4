def normalize_student_names(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for record in records:
        normalized_name = " ".join(record["name"].split()).title()
        record["name"] = normalized_name
        print(f"{record['student_id']}: {normalized_name}")
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")