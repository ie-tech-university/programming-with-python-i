from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    def __init__(self):
        self.products: list[Product] = []

    def add_product(self, name: str, price, quantity) -> Product:
        # validate first so a bad product never ends up in the list
        product = Product(name.strip(), validate_price(price), validate_quantity(quantity))
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p.name.lower()]

    @property
    def total_value(self) -> float:
        total = 0
        for p in self.products:
            total += p.total_value
        return total

    def report(self) -> str:
        lines = ["--- Inventory Report ---"]
        for p in self.products:
            lines.append(f"{p.name:<15} {p.quantity:>4} x {p.price:>8.2f} = {p.total_value:>9.2f}")
        lines.append(f"Total value: {self.total_value:.2f}")
        return "\n".join(lines)
