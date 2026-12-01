from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if not rows:
        return "No scores to summarize."
    total_score = sum(row["score"] for row in rows)
    average_score = total_score / len(rows)
    best_student = max(rows, key=lambda x: x["score"])
    return f"Average score: {average_score:.2f}. Best student: {normalize_name(best_student['name'])} with score {best_student['score']}."
