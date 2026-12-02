class Product:
    """One product in stock."""

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self) -> float:
        return self.price * self.quantity

    def __repr__(self) -> str:
        return f"Product({self.name!r}, price={self.price:.2f}, quantity={self.quantity})"
