def validate_price(price) -> float:
    """Convert to float and raise ValueError if it is not positive."""
    try:
        value = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"Price must be a number, got {price!r}")
    if value <= 0:
        raise ValueError(f"Price must be positive, got {value}")
    return value


def validate_quantity(qty) -> int:
    """Convert to int and raise ValueError if it is negative."""
    try:
        value = int(qty)
    except (TypeError, ValueError):
        raise ValueError(f"Quantity must be a whole number, got {qty!r}")
    if value < 0:
        raise ValueError(f"Quantity cannot be negative, got {value}")
    return value
