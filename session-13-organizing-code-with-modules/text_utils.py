import re


def clean_text(text: str) -> str:
    return text.strip()

def count_words(text: str) -> int:
    return len(text.split())


def extract_emails(text: str) -> list[str]:
    pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
    return re.findall(pattern, text)

if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
