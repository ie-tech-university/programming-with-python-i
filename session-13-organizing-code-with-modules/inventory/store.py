from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self) -> None:
        self.products = []

    def add_product(self, name, price, quantity) -> None:
        price = validate_price(price)
        quantity = validate_quantity(quantity)
        product = Product(name, price, quantity)
        self.products.append(product)

    def search(self, keyword) -> list[Product]:
        return [
            product for product in self.products 
            if keyword.lower() in product.name.lower()
        ]

    @property
    def total_value(self) -> float:
        return sum(product.total_value for product in self.products)

    def report(self) -> None:
        print("INVENTORY REPORT")
        for product in self.products:
            print(product)

        print(f"Total inventory value: €{self.total_value:.2f}")
