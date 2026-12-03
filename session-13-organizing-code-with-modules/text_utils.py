import re


def clean_text(text: str) -> str:
    """Collapse repeated whitespace and strip leading/trailing spaces."""
    return " ".join(text.split())


def count_words(text: str) -> int:
    """Count words after normalizing whitespace."""
    cleaned = clean_text(text)
    if not cleaned:
        return 0
    return len(cleaned.split())


def extract_emails(text: str) -> list[str]:
    """Return all email-shaped strings found in text."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
