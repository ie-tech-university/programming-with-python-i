from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv.add_product("Laptop", 899.99, 5)
    inv.add_product("Laptop Stand", 29.5, 20)
    inv.add_product("Mouse", 15, 40)
    print("Search 'laptop':", inv.search("laptop"))
    print(inv.report())


if __name__ == "__main__":
    main()
