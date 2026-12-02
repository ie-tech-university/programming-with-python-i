from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product("Laptop", 999.99, 3)
    inv.add_product("Mouse", "25.50", "10")
    inv.add_product("USB cable", 5, 40)

    try:
        inv.add_product("Broken", -10, 1)
    except ValueError as e:
        print("Rejected:", e)

    print("Search 'mouse':", inv.search("mouse"))
    print(inv.report())


if __name__ == "__main__":
    main()
