from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv.add_product("Laptop", 999.99, 3)
    inv.add_product("USB cable", "4.50", "40")   # text from a form is converted
    inv.add_product("Laptop stand", 35, 10)

    try:
        inv.add_product("Mouse", -10, 5)
    except ValueError as error:
        print("Rejected:", error)

    print("Search 'laptop':", inv.search("laptop"))
    print(inv.report())


if __name__ == "__main__":
    main()
