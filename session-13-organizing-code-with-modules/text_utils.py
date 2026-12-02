import re


def clean_text(text: str) -> str:
    # TODO: collapse repeated whitespace and strip the ends
    clean_text = text.split()
    clean_text = " ".join(clean_text)

    return clean_text


def count_words(text: str) -> int:
    # TODO: count the words of the cleaned text
    count = len(text.split())
    return count


def extract_emails(text: str) -> list[str]:
    # TODO: return every email-shaped string (use re.findall)
    cleaned = text.strip()
    pattern = r"[\w.%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}"
    return re.findall(pattern, cleaned)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
