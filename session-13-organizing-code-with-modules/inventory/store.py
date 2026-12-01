from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price, quantity):
        price = validate_price(price)
        quantity = validate_quantity(quantity)
        self.products[name] = Product(name, price, quantity)

    def search(self, name):
        return self.products.get(name)

    @property
    def total_value(self):
        return sum(product.total_value for product in self.products.values())

    def report(self):
        lines = [repr(product) for product in self.products.values()]
        lines.append(f"Total inventory value: {self.total_value}")
        return "\n".join(lines)
