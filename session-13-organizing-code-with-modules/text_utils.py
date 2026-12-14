import re


def clean_text(text: str) -> str:
    # TODO: collapse repeated whitespace and strip the ends
    return " ".join(text.split())


def count_words(text: str) -> int:
    # TODO: count the words of the cleaned text
    cleaned = clean_text(text)
    if cleaned == "":
        return 0
    return len(cleaned.split(" "))


def extract_emails(text: str) -> list[str]:
    # TODO: return every email-shaped string (use re.findall)
    return re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
