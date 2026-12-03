from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self):
        self.products = []

    def add_product(self, name, price, quantity):
        price = validate_price(price)
        quantity = validate_quantity(quantity)

        product = Product(name, price, quantity)
        self.products.append(product)

    def search(self, keyword):
        results = []

        for product in self.products:
            if keyword.lower() in product.name.lower():
                results.append(product)

        return results

    @property
    def total_value(self):
        return sum(product.total_value for product in self.products)

    def report(self):
        lines = ["--- Inventory Report ---"]

        for product in self.products:
            lines.append(str(product))

        lines.append(f"Total inventory value: ${self.total_value:.2f}")

        return "\n".join(lines)
