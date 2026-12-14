import re


def clean_text(text: str) -> str:
    # TODO: collapse repeated whitespace and strip the ends
    return " ".join(text.split())


def count_words(text: str) -> int:
    # TODO: count the words of the cleaned text
    cleaned = clean_text(text)
    return len(cleaned.split()) if cleaned else 0


def extract_emails(text: str) -> list[str]:
    # TODO: return every email-shaped string (use re.findall)
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    return re.findall(pattern, text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
