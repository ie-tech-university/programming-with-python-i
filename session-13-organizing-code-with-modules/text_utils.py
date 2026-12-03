import re


def clean_text(text: str) -> str:
    # TODO: collapse repeated whitespace and strip the ends
    cleaned_text = re.sub(r"\s+", " ", text).strip()
    return cleaned_text


def count_words(text: str) -> int:
    # TODO: count the words of the cleaned text
    cleaned_text = clean_text(text)
    if cleaned_text == "":
        return 0
    word_list = cleaned_text.split(" ")
    return len(word_list)


def extract_emails(text: str) -> list[str]:
    # TODO: return every email-shaped string (use re.findall)
    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+"
    email_list = re.findall(email_pattern, text)
    return email_list


if __name__ == "__main__":
    test = "  Contact  alice@email.com  or bob@work.org   for details  "
    print(clean_text(test))
    print(count_words(test))
    print(extract_emails(test))
