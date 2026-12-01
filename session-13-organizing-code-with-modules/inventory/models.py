class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self):
        return self.price * self.quantity

    def __repr__(self):
        return f"Product({self.name!r}, price={self.price:.2f}, qty={self.quantity})"
