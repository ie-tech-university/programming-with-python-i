def normalize_name(name: str) -> str:
    """Remove extra spaces and title-case the name."""
    return " ".join(name.split()).title()
