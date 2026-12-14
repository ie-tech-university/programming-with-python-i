from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if not rows:
        return "No scores to summarize."
    average = sum(row["score"] for row in rows) / len(rows)
    best = max(rows, key=lambda row: row["score"])
    return (
        f"{len(rows)} students, average score {average:.1f}. "
        f"Best student: {normalize_name(best['name'])} ({best['score']})"
    )
