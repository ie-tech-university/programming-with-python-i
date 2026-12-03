def normalize_name(name: str) -> str:
    """Remove extra spaces and title-case the name."""
    # TODO: return a cleaned name
    cleaned_name = " ".join(name.split())
    return cleaned_name.title()
