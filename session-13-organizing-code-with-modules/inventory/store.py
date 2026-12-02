from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    """A collection of Product objects."""

    def __init__(self):
        self.products = []

    def add_product(self, name: str, price, quantity) -> Product:
        """Validate the data, create a Product and store it."""
        product = Product(name.strip(), validate_price(price), validate_quantity(quantity))
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        """Return products whose name contains the keyword (case-insensitive)."""
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p.name.lower()]

    @property
    def total_value(self) -> float:
        return sum(p.total_value for p in self.products)

    def report(self) -> str:
        """Return a readable inventory report."""
        lines = ["===== INVENTORY REPORT ====="]
        for p in self.products:
            lines.append(f"{p.name:<15} {p.quantity:>4} x {p.price:>8.2f} = {p.total_value:>9.2f}")
        lines.append(f"{'TOTAL':<15} {self.total_value:>32.2f}")
        return "\n".join(lines)
