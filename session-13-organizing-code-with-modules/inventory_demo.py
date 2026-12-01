from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product("Laptop", 999.99, 5)
    inv.add_product("Mouse", "19.50", 40)  # strings get converted by the validators
    inv.add_product("Laptop Stand", 35, 12)

    try:
        inv.add_product("Broken", -5, 1)
    except ValueError as e:
        print("could not add product:", e)

    print("search 'laptop':", inv.search("laptop"))
    print(inv.report())


if __name__ == "__main__":
    main()
