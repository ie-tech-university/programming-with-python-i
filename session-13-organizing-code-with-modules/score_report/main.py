from reports import summarize_scores


def main() -> None:
    rows = [{"name": " jane doe ", "score": 92}, {"name": "john", "score": 88}]
    print(summarize_scores(rows))


if __name__ == "__main__":
    main()
