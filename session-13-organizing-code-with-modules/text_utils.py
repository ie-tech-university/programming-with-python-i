import re


def clean_text(text: str) -> str:
    # TODO: collapse repeated whitespace and strip the ends
    return " ".join(text.split())


def count_words(text: str) -> int:
    # TODO: count the words of the cleaned text
    cleaned_text = clean_text(text)
    return len(cleaned_text.split())


def extract_emails(text: str) -> list[str]:
    # TODO: return every email-shaped string (use re.findall)
    email_pattern = r"\w[\w.]+@[\w.]+"
    return re.findall(email_pattern,text)


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
