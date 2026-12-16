def clean_input(string: str) -> str:
    """Return text with surrounding spaces removed and letters lowercased."""
    return string.strip().lower()

def format_currency(number: float) -> str:
    """Return amount formatted as a dollar string, for example $1,234.56."""
    return f"${number:,.2f}"
