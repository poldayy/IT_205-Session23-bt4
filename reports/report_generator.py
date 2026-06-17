import datetime
from utils.score_utils import calculate_average, classify_student


REPORT_FILE = "learning_report.txt"


def display_student_scores(records: list) -> None:
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    for index, student in enumerate(records, start=1):
        avg  = calculate_average(student["scores"])
        rank = classify_student(avg)
        print(
            f"{index}. [{student['student_id']}] {student['name']:<14} | "
            f"Điểm: {student['scores']} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )
    print("---------------------------------")


def export_learning_report(records: list) -> None:
    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed_count   = 0
    failed_count   = 0

    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed_count += 1
        else:
            failed_count += 1

    created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report_lines = [
        "===== BÁO CÁO HỌC TẬP RIKKEI ACADEMY =====",
        f"Thời gian tạo báo cáo : {created_at}",
        f"Tổng số sinh viên     : {total_students}",
        f"Số sinh viên đạt yêu cầu (ĐTB >= 5.0) : {passed_count}",
        f"Số sinh viên cần cải thiện (ĐTB < 5.0): {failed_count}",
        "============================================",
        "\nCHI TIẾT TỪNG SINH VIÊN:",
    ]

    for student in records:
        avg  = calculate_average(student["scores"])
        rank = classify_student(avg)
        report_lines.append(
            f"  [{student['student_id']}] {student['name']} | ĐTB: {avg:.2f} - {rank}"
        )

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_count}")
    print(f"Số sinh viên cần cải thiện: {failed_count}")
    print(f">> Đã xuất báo cáo ra file {REPORT_FILE}")