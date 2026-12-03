from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    inv.add_product("Laptop", 1200.00, 3)
    inv.add_product("Wireless Mouse", 29.99, 15)
    inv.add_product("Mechanical Keyboard", 89.50, 8)
    inv.add_product("Mouse Pad", 14.00, 20)

    print("Search results for 'mouse':")
    for item in inv.search("mouse"):
        print(f"  - {item}")

    print()
    print(inv.report())


if __name__ == "__main__":
    main()
