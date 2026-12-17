import math


def validate_price(price) -> float:
    try:
        converted = float(price)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(f"Invalid price: {price}") from error
    if not math.isfinite(converted) or converted <= 0:
        raise ValueError(f"Invalid price: {price}")
    return converted


def validate_quantity(qty) -> int:
    try:
        converted = int(qty)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(f"Invalid quantity: {qty}") from error
    if converted < 0:
        raise ValueError(f"Invalid quantity: {qty}")
    return converted
