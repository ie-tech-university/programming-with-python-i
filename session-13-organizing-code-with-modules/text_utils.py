import re


def clean_text(text: str) -> str:
    # split() with no args already handles tabs, newlines and repeated spaces
    return " ".join(text.split())


def count_words(text: str) -> int:
    cleaned = clean_text(text)
    if not cleaned:
        return 0
    return len(cleaned.split(" "))


def extract_emails(text: str) -> list[str]:
    # only checks the shape of the address, not if it really exists
    pattern = r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
