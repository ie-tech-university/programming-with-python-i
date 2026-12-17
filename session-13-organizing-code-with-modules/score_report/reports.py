from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    if not rows:
        return "No scores available."

    normalized = [
        (normalize_name(str(row["name"])), float(row["score"]))
        for row in rows
    ]
    average = sum(score for _, score in normalized) / len(normalized)
    best_name, best_score = max(normalized, key=lambda item: item[1])

    return (
        f"Average score: {average:.1f}; "
        f"Best: {best_name} ({best_score:.1f})"
    )
