from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, name, price, quantity):
        clean_name = name.strip()
        valid_price = validate_price(price)
        valid_quantity = validate_quantity(quantity)

        product = Product(clean_name, valid_price, valid_quantity)
        self.products.append(product)
        return product

    def search(self, keyword):
        keyword = keyword.lower()
        results = []
        for product in self.products:
            if keyword in product.name.lower():
                results.append(product)
        return results

    @property
    def total_value(self):
        total = 0
        for product in self.products:
            total += product.total_value
        return total

    def report(self):
        lines = ["--- Inventory Report ---"]
        for product in self.products:
            lines.append(
                f"{product.name:<15} {product.quantity:>4} x {product.price:>8.2f} = {product.total_value:>9.2f}"
            )
        lines.append(f"Total value: {self.total_value:.2f}")
        return "\n".join(lines)
