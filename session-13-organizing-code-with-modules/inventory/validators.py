import math


def validate_price(price) -> float:
    """Convert price to float and ensure it is finite and strictly positive."""
    if isinstance(price, bool):
        raise ValueError(f"Invalid price: {price!r}")
    try:
        value = float(price)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Price must be a number: {price!r}") from exc
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"Price must be positive: {value}")
    return value


def validate_quantity(qty) -> int:
    """Convert quantity to int and ensure it is a non-negative whole number."""
    if isinstance(qty, bool) or (isinstance(qty, float) and not qty.is_integer()):
        raise ValueError(f"Quantity must be a whole number: {qty!r}")
    try:
        value = int(qty)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Quantity must be an integer: {qty!r}") from exc
    if value < 0:
        raise ValueError(f"Quantity cannot be negative: {value}")
    return value
