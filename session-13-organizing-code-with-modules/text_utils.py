import re


def clean_text(text: str) -> str:
    """Collapse repeated whitespace and strip the ends."""
    return " ".join(text.split())


def count_words(text: str) -> int:
    """Count the words of the cleaned text."""
    cleaned = clean_text(text)
    return len(cleaned.split()) if cleaned else 0


def extract_emails(text: str) -> list[str]:
    """Return every email-shaped string in the text."""
    return re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
