from inventory.validators import validate_price, validate_quantity


class Product:
    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = validate_price(price)
        self.quantity = validate_quantity(quantity)

    @property
    def total_value(self) -> float:
        return self.price * self.quantity

    def __repr__(self) -> str:
        return (
            f"Product(name={self.name!r}, price={self.price:.2f}, "
            f"quantity={self.quantity})"
        )
