def validate_price(price) -> float:
    """Convert to float; raise ValueError if it is not a positive number."""
    try:
        value = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"price must be a number, got {price!r}")
    if value <= 0:
        raise ValueError(f"price must be positive, got {value}")
    return value


def validate_quantity(qty) -> int:
    """Convert to int; raise ValueError if it is negative."""
    try:
        value = int(qty)
    except (TypeError, ValueError):
        raise ValueError(f"quantity must be a whole number, got {qty!r}")
    if value < 0:
        raise ValueError(f"quantity cannot be negative, got {value}")
    return value
