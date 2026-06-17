"""
Package utils - Module random_utils.py
Sinh mã bài tập ngẫu nhiên theo định dạng PY-XXXX.

Kiểu import: import module (giữ nguyên namespace để rõ nguồn gốc)
"""

# Sử dụng 2 module chuẩn: random và string
import random
import string


def generate_assignment_code() -> str:
    """
    Sinh mã bài tập ngẫu nhiên định dạng PY-[4 ký tự chữ hoa hoặc số].

    Input:  None
    Output: str — mã bài tập, ví dụ "PY-A8K2"

    Pseudocode:
        1. Tạo pool gồm chữ hoa (string.ascii_uppercase) + chữ số (string.digits)
        2. random.choices(pool, k=4) → chọn ngẫu nhiên 4 ký tự có lặp lại
        3. Ghép thành chuỗi và thêm tiền tố "PY-"
    """
    pool     = string.ascii_uppercase + string.digits
    suffix   = "".join(random.choices(pool, k=4))
    return f"PY-{suffix}"