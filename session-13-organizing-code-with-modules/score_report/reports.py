from helpers import normalize_name


def summarize_scores(rows: list[dict]) -> str:
    """Create a simple summary message for score records."""
    # TODO: handle an empty list, compute the average score,
    if len(rows) == 0 : 
        return "No scores available"

    average = sum(s['score'] for s in rows)/len(rows)

    # find the best student, and return a readable string
    best_student = max(rows, key= lambda s: s["score"])
    return f"Average: {average:.2f}, Best student: {normalize_name(best_student['name'])} : {best_student['score']}"
