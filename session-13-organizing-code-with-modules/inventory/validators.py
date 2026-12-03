def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive
    price = float(price)
    if price <= 0:
        raise ValueError(f"Price must be positive: {price}")
    return price


def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative
    qty = int(qty)
    if qty < 0:
        raise ValueError(f"Quantity cannot be negative: {qty}")
    return qty
