class Product:
    # TODO: __init__(name, price, quantity), total_value property, __repr__
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total_value(self) -> float:
        return self.price*self.quantity

    def __repr__(self):
        return f'{self.name}: {self.price}: {self.quantity}'
