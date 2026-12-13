from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product("Laptop", 999.99, 5)
    inv.add_product("Mouse", "19.50", "40")
    inv.add_product("USB-C cable", 8, 100)

    try:
        inv.add_product("Broken item", -5, 1)
    except ValueError as error:
        print("Rejected:", error)

    print("Search 'mouse':", inv.search("mouse"))
    print()
    print(inv.report())


if __name__ == "__main__":
    main()
