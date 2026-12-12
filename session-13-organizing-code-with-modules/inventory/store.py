from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, name: str, price, quantity) -> Product:
        product = Product(name.strip(), validate_price(price), validate_quantity(quantity))
        self.products.append(product)
        return product

    def search(self, keyword: str) -> list[Product]:
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p.name.lower()]

    @property
    def total_value(self) -> float:
        return sum(p.total_value for p in self.products)

    def report(self) -> None:
        print("INVENTORY REPORT")
        for p in self.products:
            print(f"  {p.name:<12} {p.quantity:>4} x {p.price:>8.2f} = {p.total_value:>9.2f}")
        print(f"  Total value: {self.total_value:.2f}")
