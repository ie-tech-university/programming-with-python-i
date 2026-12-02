from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    # find the best student, and return a readable string
    if not rows or len(rows) == 0:
        return None
    else:
        best = max(rows, key=lambda s: s["score"])
        return f"Top student is {normalize_name(best["name"])}"
