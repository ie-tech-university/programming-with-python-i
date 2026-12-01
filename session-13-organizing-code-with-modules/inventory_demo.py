from inventory.store import Inventory


def main() -> None:
    inv = Inventory()

    inv.add_product("Widget", 9.99, 10)
    inv.add_product("Gadget", 19.99, 5)
    inv.add_product("Gizmo", 4.99, 20)

    found = inv.search("Gadget")
    print(f"Found: {found}")

    print(inv.report())


if __name__ == "__main__":
    main()
