from inventory.store import Inventory


def main() -> None:
    inv = Inventory()
    products_to_add = [
        ("Widget", 10.99, 100),
        ("Gadget", 15.49, 50),
        ("Thingamajig", 7.25, 200),
    ]
    search_keyword = "Gadget"
    search_results = []
    for name, price, quantity in products_to_add:
        inv.add_product(name, price, quantity)
        if search_keyword.lower() in name.lower():
            search_results.append(name)
    print("Search results for keyword:", search_keyword)
    for result in search_results:
        print(result)
    print("\nInventory Report:")
    print(inv.report())
    # TODO: add a few products, search by keyword, and print the report


if __name__ == "__main__":
    main()
