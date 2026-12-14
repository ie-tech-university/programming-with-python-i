from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if len(rows) == 0:
        return "No scores to summarize."

    total = 0
    for row in rows:
        total = total + row["score"]
    average = total / len(rows)

    best = max(rows, key=lambda row: row["score"])
    best_name = normalize_name(best["name"])

    return f"{len(rows)} students, average {average:.1f}, best: {best_name} ({best['score']})"
