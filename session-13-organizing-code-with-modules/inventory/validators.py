def validate_price(price) -> float:
    # TODO: convert to float and raise ValueError if it is not positive
    price = float(price)
    if not price > 0:
        raise ValueError("Price must be a positive number")
    return price

def validate_quantity(qty) -> int:
    # TODO: convert to int and raise ValueError if it is negative 
    try:
        q = float(qty)
        if q < 0:
            raise ValueError("Quantity must be a non-negative number")
        q = int(q)
    except:
        raise ValueError("Quantity must be a non-negative number")

    return q
