from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    """Manage a collection of validated Product records."""

    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, name: str, price, quantity) -> Product:
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Product name cannot be empty.")
        valid_price = validate_price(price)
        valid_qty = validate_quantity(quantity)
        product = Product(cleaned_name, valid_price, valid_qty)
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        term = keyword.strip().lower()
        return [p for p in self.products if term in p.name.lower()]

    @property
    def total_value(self) -> float:
        return round(sum(p.total_value for p in self.products), 2)

    def report(self) -> str:
        if not self.products:
            return "INVENTORY REPORT\n  (empty)"
        lines = ["INVENTORY REPORT", "-" * 56]
        for product in self.products:
            unit_price = f"${product.price:,.2f}"
            line_total = f"${product.total_value:,.2f}"
            lines.append(
                f"  {product.name:<22} | {product.quantity:>3} x "
                f"{unit_price:>10} = {line_total:>10}"
            )
        lines.append("-" * 56)
        lines.append(f"  Total inventory value: ${self.total_value:,.2f}")
        return "\n".join(lines)
