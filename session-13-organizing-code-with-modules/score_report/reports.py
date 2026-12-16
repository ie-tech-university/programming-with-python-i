from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    if len(rows) == 0:
        return "Empty list"
    total_score = 0
    for student in rows:
        total_score += student['score']
    average_score = total_score / len(rows)
    best = max(rows, key=lambda student: student['score'])
    best_student = normalize_name(best['name'])
    return f"The best student is {best_student}, with a score of {best['score']}\nClass Average: {average_score}"
