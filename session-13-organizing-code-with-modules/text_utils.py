import re


def clean_text(text: str) -> str:
    return " ".join(text.split())


def count_words(text: str) -> int:
    cleaned = clean_text(text)
    return len(cleaned.split()) if cleaned else 0


def extract_emails(text: str) -> list[str]:
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
