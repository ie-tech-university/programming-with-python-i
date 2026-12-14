def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive
    try:
        price = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"Price must be a number, got {price!r}.")
    if price <= 0:
        raise ValueError(f"Price must be positive, got {price}.")
    return price


def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative
    try:
        qty = int(qty)
    except (TypeError, ValueError):
        raise ValueError(f"Quantity must be a whole number, got {qty!r}.")
    if qty < 0:
        raise ValueError(f"Quantity cannot be negative, got {qty}.")
    return qty
