from inventory.models import Product
from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product(Product("Wireless Mouse", 29.99, 12))
    inv.add_product(Product("Mechanical Keyboard", 89.50, 6))
    inv.add_product(Product("USB Cable", 7.25, 25))

    print("Search 'key':", inv.search("key"))
    inv.report()


if __name__ == "__main__":
    main()
