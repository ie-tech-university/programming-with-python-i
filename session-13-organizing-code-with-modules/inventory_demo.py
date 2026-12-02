from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    # TODO: add a few products, search by keyword, and print the report
    inv.add_product("Apple", 0.5, 100)
    inv.add_product("Banana", 0.3, 150)
    print(inv.search("Apple"))
    for report_line in inv.report():
        print(report_line)

if __name__ == "__main__":
    main()
