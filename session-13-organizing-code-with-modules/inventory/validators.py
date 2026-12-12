def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive
    price = float(price)
    if price <= 0:
        raise ValueError("Price must be positive")
    return price


def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative
    quantity = int(qty)
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return quantity
