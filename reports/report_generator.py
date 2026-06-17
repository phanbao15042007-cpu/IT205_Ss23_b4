from datetime import datetime
from colorama import Fore, Style, init
from utils.score_utils import calculate_average, classify_student

init(autoreset=True)

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, record in enumerate(records, 1):
        avg = calculate_average(record["scores"])
        rank = classify_student(avg)
        print(f"{i}. [{record['student_id']}] {record['name']} | Điểm: {record['scores']} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 33)

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = sum(1 for r in records if calculate_average(r["scores"]) >= 5.0)
    failed = total - passed

    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số sinh viên đạt yêu cầu: {passed}")
    print(f"Số sinh viên cần cải thiện: {failed}")

    try:
        with open("learning_report.txt", "w", encoding="utf-8") as f:
            f.write("BÁO CÁO HỌC TẬP RIKKEI ACADEMY\n")
            f.write(f"Thời gian tạo báo cáo: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("-" * 35 + "\n")
            f.write(f"Tổng số sinh viên: {total}\n")
            f.write(f"Số sinh viên đạt yêu cầu: {passed}\n")
            f.write(f"Số sinh viên cần cải thiện: {failed}\n")
        print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"Đã xảy ra lỗi khi ghi file: {e}" + Style.RESET_ALL)