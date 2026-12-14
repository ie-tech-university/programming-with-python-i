from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self) -> None:
        self.products = []

    def add_product(self, name: str, price, quantity) -> Product:
        name = " ".join(name.split())
        if name == "":
            raise ValueError("Product name cannot be empty.")
        price = validate_price(price)
        quantity = validate_quantity(quantity)
        product = Product(name, price, quantity)
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        keyword = keyword.lower().strip()
        return [product for product in self.products if keyword in product.name.lower()]

    @property
    def total_value(self) -> float:
        total = 0.0
        for product in self.products:
            total = total + product.total_value
        return total

    def report(self) -> str:
        if len(self.products) == 0:
            return "Inventory is empty."
        lines = ["===== INVENTORY REPORT =====",
                 f"{'Product':<15}{'Price':>8}{'Qty':>6}{'Value':>10}"]
        for product in self.products:
            lines.append(f"{product.name:<15}{product.price:>8.2f}{product.quantity:>6}{product.total_value:>10.2f}")
        lines.append(f"{'Total value':<29}{self.total_value:>10.2f}")
        return "\n".join(lines)
