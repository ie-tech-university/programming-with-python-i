from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if not rows:
        return "No score records available."

    average = sum(row["score"] for row in rows) / len(rows)

    best_student = max(rows, key=lambda row: row["score"])

    name = normalize_name(best_student["name"])

    return (
        f"Average score: {average:.2f}\n"
        f"Best student: {name} ({best_student['score']})"
    )
