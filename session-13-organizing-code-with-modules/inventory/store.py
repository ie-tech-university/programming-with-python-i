from inventory.models import Product


class Inventory:
    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, product: Product) -> None:
        self.products.append(product)

    def search(self, keyword: str) -> list[Product]:
        keyword = keyword.strip().lower()
        return [
            product for product in self.products
            if keyword in product.name.lower()
        ]

    @property
    def total_value(self) -> float:
        return sum(product.total_value for product in self.products)

    def report(self) -> None:
        print("INVENTORY REPORT")
        if not self.products:
            print("  No products.")
            print("  Total value: $0.00")
            return
        for product in self.products:
            print(f"  {product.name}: {product.quantity} @ ${product.price:.2f} = ${product.total_value:.2f}")
        print(f"  Total value: ${self.total_value:.2f}")
