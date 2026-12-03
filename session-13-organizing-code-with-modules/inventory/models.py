class Product:
    """Represent a single product in the inventory."""

    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name.strip()
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self) -> float:
        return round(self.price * self.quantity, 2)

    def __repr__(self) -> str:
        return (
            f"Product(name={self.name!r}, price={self.price:.2f}, "
            f"quantity={self.quantity})"
        )
