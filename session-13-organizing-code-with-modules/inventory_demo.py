from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv.add_product("Laptop", 899.99, 5)
    inv.add_product("Mouse", 19.50, 40)
    inv.add_product("Keyboard", 45, 15)
    inv.add_product("Monitor", 189.00, 8)

    # An invalid product is rejected by the validators
    try:
        inv.add_product("Broken", -5, 2)
    except ValueError as error:
        print(f"Rejected: {error}")

    product_matches = inv.search("mo")
    print("Search results for 'mo':")
    for product in product_matches:
        print(" ", product)

    print()
    print(inv.report())


if __name__ == "__main__":
    main()
