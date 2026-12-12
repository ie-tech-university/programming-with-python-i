class Product:
    # TODO: __init__(name, price, quantity), total_value property, __repr__
    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self) -> float:
        return self.price * self.quantity

    def __repr__(self) -> str:
        return f"{self.name}: €{self.price:.2f} x {self.quantity}"
