from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report

    inv.add_product("Shampoo Dove", 10.00, 10)
    inv.add_product("Shampoo Nivea", 11.00, 10)
    inv.add_product("Soap", 5.00, 5)
    inv.add_product("Cleanser", 20.00, 20)

    products = inv.search("shampoo")
    print(products)

    inv.report()

if __name__ == "__main__":
    main()
