from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    if not rows:
        return "No scores available."

    average = sum(row["score"] for row in rows) / len(rows)
    best = max(rows, key=lambda row: row["score"])
    best_name = normalize_name(best["name"])
    return (
        f"Students: {len(rows)} | Average score: {average:.1f} | "
        f"Best student: {best_name} ({best['score']})"
    )
