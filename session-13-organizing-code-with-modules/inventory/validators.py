def validate_price(price) -> float:
    value = float(price)
    if value <= 0:
        raise ValueError("price must be positive")
    return value


def validate_quantity(qty) -> int:
    value = int(qty)
    if value < 0:
        raise ValueError("quantity must not be negative")
    return value
