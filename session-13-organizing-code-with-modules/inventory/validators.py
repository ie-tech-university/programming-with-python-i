def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive
    try:
        price_value = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"Invalid price: {price!r}")
    if price_value <= 0:
        raise ValueError("Price must be positive.")
    return price_value


def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative
    try:
        quantity_value = int(qty)
    except (TypeError, ValueError):
        raise ValueError(f"Invalid quantity: {qty!r}")
    if quantity_value < 0:
        raise ValueError("Quantity cannot be negative.")
    return quantity_value
