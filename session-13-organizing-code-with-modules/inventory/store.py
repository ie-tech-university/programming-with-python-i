from inventory.models import Product
from inventory.validators import validate_price, validate_quantity


class Inventory:
    # TODO: __init__, add_product, search, total_value property, report
    def __init__(self):
        self.stocks = []

    def add_product(self, name, price, quantity):
        validate_price(price)
        validate_quantity(quantity)
        self.stocks.append(Product(name, price, quantity))

    def search(self, name):
        result = []
        for stock in self.stocks:
            if name.lower() in stock.name.lower():
                result.append(stock.name)
        return result

    @property
    def total_value(self):
        total = 0
        for stock in self.stocks:
            total += stock.price * stock.quantity
        return total

    def report(self):
        report = []
        for stock in self.stocks:
            report.append(f"{stock.name}: {stock.quantity} units at ${stock.price} each, total value: ${stock.total_value}")
        return report


