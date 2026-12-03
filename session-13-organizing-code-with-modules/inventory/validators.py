def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive

    try: 
        value = float(price)
    except (ValueError, TypeError):
        raise ValueError("Cannot convert price to float")

    if not value>0:
        raise ValueError("Price is not positive")

    return value


def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative
    try:
        value = int(qty)
    except (ValueError, TypeError):
        raise ValueError("Cannot convert quantity to integer")

    if value<0:
        raise ValueError("quantity cannot be negative")

    return value
