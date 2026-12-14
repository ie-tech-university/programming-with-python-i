from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, name: str, price, quantity) -> Product:
        product = Product(name, validate_price(price), validate_quantity(quantity))
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p.name.lower()]

    @property
    def total_value(self) -> float:
        return sum(p.total_value for p in self.products)

    def report(self) -> str:
        lines = ["INVENTORY REPORT"]
        for p in self.products:
            lines.append(f"  {p.name}: {p.quantity} x ${p.price:.2f} = ${p.total_value:.2f}")
        lines.append(f"  Total value: ${self.total_value:.2f}")
        return "\n".join(lines)
