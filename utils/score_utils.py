"""
Package utils - Module score_utils.py
Xử lý tính toán điểm số và phân loại học lực sinh viên.

Kiểu import: import module (không dùng from ... import * để tránh ô nhiễm namespace)
"""


def calculate_average(scores: list) -> float:
    """
    Tính điểm trung bình từ danh sách điểm.

    Input:  scores — list các điểm (có thể rỗng hoặc chứa giá trị không hợp lệ)
    Output: float — điểm trung bình, trả về 0.0 nếu không có điểm hợp lệ

    Pseudocode:
        1. Lọc ra các phần tử là số thực/nguyên (bẫy 2, bẫy 3)
        2. Nếu danh sách sau lọc rỗng → trả về 0.0
        3. Trả về tổng / số lượng phần tử hợp lệ
    """
    # Bẫy 2 & 3: lọc bỏ giá trị không phải số, bỏ qua TypeError/ValueError
    valid_scores = []
    for score in scores:
        if isinstance(score, (int, float)):
            valid_scores.append(score)

    if not valid_scores:
        return 0.0

    return sum(valid_scores) / len(valid_scores)


def classify_student(average: float) -> str:
    """
    Phân loại học lực dựa trên điểm trung bình.

    Input:  average — float, điểm trung bình
    Output: str — nhãn học lực ("Giỏi" / "Khá" / "Trung bình" / "Yếu")

    Pseudocode:
        if average >= 8.0  → "Giỏi"
        if average >= 6.5  → "Khá"
        if average >= 5.0  → "Trung bình"
        else               → "Yếu"
    """
    if average >= 8.0:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"