from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv = Inventory()

    inv.add_product("Laptop", 1000, 3)
    inv.add_product("Keyboard", 50, 5)
    inv.add_product("Mouse", 25, 10)

    print("Search results:")
    print(inv.search("keyboard"))

    print()
    print(inv.report())


if __name__ == "__main__":
    main()
