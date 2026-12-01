class Product:
    # TODO: __init__(name, price, quantity), total_value property, __repr__
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity
    @property
    def total_value(self):
        return self.quantity * self.price
    def __repr__(self):
        return f"Product({self.name}, {self.price}, {self.quantity})"
