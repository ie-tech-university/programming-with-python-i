from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product("Laptop", 899.99, 3)
    inv.add_product("Mouse", "19.50", "25")   # strings get converted by the validators
    inv.add_product("USB Cable", 7.9, 40)

    try:
        inv.add_product("Broken", -5, 1)
    except ValueError as error:
        print("Not added:", error)

    print("Search 'us':", inv.search("us"))
    inv.report()


if __name__ == "__main__":
    main()
