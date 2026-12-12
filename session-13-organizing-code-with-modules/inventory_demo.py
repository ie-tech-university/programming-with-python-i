from inventory.store import Inventory


def main() -> None:
    # TODO: add a few products, search by keyword, and print the report
    inv = Inventory()
    inv.add_product("Laptop", 1200, 5)
    inv.add_product("Smartphone", 800, 10)
    inv.add_product("Tablet", 400, 15)
    inv.add_product("Monitor", 200, 20)
    inv.add_product("Keyboard", 50, 30)
    inv.add_product("Mouse", 30, 40)
    inv.add_product("Headphones", 100, 50)
    inv.add_product("Speakers", 150, 60)
    inv.add_product("Camera", 300, 70)
    inv.add_product("Webcam", 250, 80)
    inv.add_product("Printer", 180, 90)
    inv.add_product("Scanner", 120, 100)
    inv.add_product("Multifunctional", 240, 110)
    inv.add_product("Projector", 320, 120)
    inv.add_product("Screen protector", 60, 130)
    inv.add_product("Case", 80, 140)
    inv.add_product("Power bank", 50, 150)
    inv.add_product("Battery", 30, 160)
    inv.add_product("Charger", 40, 170)
    inv.add_product("Adapter", 20, 180)
    inv.add_product("Cable", 10, 190)
    inv.add_product("Earbuds", 50, 200)
    inv.add_product("External SSD", 150, 210)
    inv.add_product("Security Camera", 300, 220)

    print("Search results:")
    print(inv.search("lap"))
    print(inv.search("camera"))
    print(inv.search("HEADPHONES"))
    print(inv.search("banana"))

    inv.report()

if __name__ == "__main__":
    main()
