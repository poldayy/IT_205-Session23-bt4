"""
Package utils - Module string_utils.py
Chuẩn hóa chuỗi tên sinh viên.

Kiểu import: from module import function (import tường minh từng hàm cần dùng)
"""


def normalize_student_names(records: list) -> None:
    """
    Chuẩn hóa tên sinh viên trực tiếp trên danh sách (in-place).

    Input:  records — list các dict sinh viên
    Output: None (sửa trực tiếp trường "name" trong từng dict)

    Pseudocode:
        Với mỗi sinh viên trong records:
            1. .strip()           → xóa khoảng trắng đầu/cuối
            2. .split()           → tách thành list từ (tự gộp nhiều space thành 1)
            3. " ".join(...)      → nối lại với đúng 1 khoảng trắng
            4. .title()           → viết hoa chữ cái đầu mỗi từ
        In kết quả sau chuẩn hóa.
    """
    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")

    # Bẫy 1: danh sách rỗng
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    for student in records:
        normalized = " ".join(student["name"].strip().split()).title()
        student["name"] = normalized
        print(f"{student['student_id']}: {student['name']}")

    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")