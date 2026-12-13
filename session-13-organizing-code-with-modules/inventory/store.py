from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, name, price, quantity):
        name = " ".join(str(name).split())
        if not name:
            raise ValueError("name cannot be empty")
        product = Product(name, validate_price(price), validate_quantity(quantity))
        self.products.append(product)
        return product

    def search(self, keyword):
        k = keyword.lower()
        return [p for p in self.products if k in p.name.lower()]

    @property
    def total_value(self):
        return sum(p.total_value for p in self.products)

    def report(self):
        lines = ["INVENTORY REPORT", "-" * 40]
        for p in self.products:
            lines.append(f"{p.name:<15} {p.quantity:>4} x €{p.price:>7.2f} = €{p.total_value:>9.2f}")
        lines.append("-" * 40)
        lines.append(f"{'TOTAL':<15} {'':>16} €{self.total_value:>9.2f}")
        return "\n".join(lines)
