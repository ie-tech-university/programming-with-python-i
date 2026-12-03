from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self, products: list | None=None):
        self.products = [] if products is None else list(products)

    def add_product(self, name, price, quantity):

        price_validated = validate_price(price)
        quantity_validated = validate_quantity(quantity)

        product = Product(name,price_validated, quantity_validated)

        self.products.append(product)

    @property
    def total_value(self):
        return sum(p.total_value for p in self.products)

    def search(self, keyword):
        return [p for p in self.products if keyword.lower() in p.name.lower()]

    def report(self):
        print("="*60)
        print("REPORT")
        print("="*60)

        print(f"{'Name':<15} | {'Quantity':>15} | {'Price':>15} | {'Total':>15}")
        print("-"*60)
        for p in self.products:
            print(f"{p.name:<15} | {p.quantity:>15} | {p.price:>15.2f} | {p.total_value:>15.2f}")

        print(f'Total = {self.total_value:>60.2f}')



