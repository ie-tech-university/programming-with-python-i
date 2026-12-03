from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if not rows:
        return "No scores available."

    total_score = sum(row["score"] for row in rows)
    average_score = total_score / len(rows)

    best_row = max(rows, key=lambda row: row["score"])
    best_name = normalize_name(best_row["name"])

    return f"Average score: {average_score:.2f} | Best student: {best_name} ({best_row['score']})"
