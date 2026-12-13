from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    if not rows:
        return "No scores to summarize."
    average = sum(r["score"] for r in rows) / len(rows)
    best = max(rows, key=lambda r: r["score"])
    return f"Average: {average:.1f} | Top student: {normalize_name(best['name'])} ({best['score']})"
