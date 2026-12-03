from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self):
        self.products = []

    def add_product(self, name, price, quantity):
        valid_price = validate_price(price)
        valid_quantity = validate_quantity(quantity)
        new_product = Product(name, valid_price, valid_quantity)
        self.products.append(new_product)
        return new_product

    def search(self, keyword):
        keyword_lower = keyword.lower()
        return [product for product in self.products if keyword_lower in product.name.lower()]

    @property
    def total_value(self):
        return sum(product.total_value for product in self.products)

    def report(self):
        report_lines = ["--- INVENTORY REPORT ---"]
        for product in self.products:
            report_lines.append(
                f"{product.name:<10} ${product.price:>8.2f} x {product.quantity:<3} = ${product.total_value:>10.2f}"
            )
        report_lines.append(f"Total inventory value: ${self.total_value:.2f}")
        return "\n".join(report_lines)
