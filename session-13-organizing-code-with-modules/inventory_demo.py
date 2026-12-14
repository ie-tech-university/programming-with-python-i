from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv.add_product("Laptop", 999.99, 5)
    inv.add_product("Laptop Bag", "49.50", "10")
    inv.add_product("Mouse", 25, 20)

    print("Search 'laptop':", inv.search("laptop"))

    try:
        inv.add_product("Broken", -5, 1)
    except ValueError as error:
        print("Rejected:", error)

    print(inv.report())


if __name__ == "__main__":
    main()
