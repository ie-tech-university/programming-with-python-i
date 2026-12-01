from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self):
        self.products = []
    def add_product(self, name: str, price: float, quantity: int):
        price = validate_price(price)
        quantity = validate_quantity(quantity)
        product = Product(name, price, quantity)
        self.products.append(product)
    def search(self, name: str):
        return [p for p in self.products if p.name == name]
    @property
    def total_value(self):
        return sum(p.total_value for p in self.products)
    def report(self):
        report_lines = [f"{p.name}: {p.quantity} @ ${p.price:.2f} each, total ${p.total_value:.2f}" for p in self.products]
        report_lines.append(f"Total inventory value: ${self.total_value:.2f}")
        return "\n".join(report_lines)
