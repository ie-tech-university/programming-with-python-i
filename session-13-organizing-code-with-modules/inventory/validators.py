def validate_price(price) -> float:
    try:
        value = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"Price must be a number, got {price!r}") from None
    if value <= 0:
        raise ValueError(f"Price must be positive, got {value}")
    return value


def validate_quantity(qty) -> int:
    try:
        value = int(qty)
    except (TypeError, ValueError):
        raise ValueError(f"Quantity must be a whole number, got {qty!r}") from None
    if value < 0:
        raise ValueError(f"Quantity cannot be negative, got {value}")
    return value
