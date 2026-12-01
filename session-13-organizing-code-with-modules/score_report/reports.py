from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    if not rows:
        return "No scores to summarize."

    scores = [row["score"] for row in rows]
    average = sum(scores) / len(scores)

    best = max(rows, key=lambda row: row["score"])
    best_name = normalize_name(best["name"])

    return f"{len(rows)} students, average score {average:.1f}. Best: {best_name} ({best['score']})"
