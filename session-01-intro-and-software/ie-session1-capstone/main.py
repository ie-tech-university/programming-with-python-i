from src.math_utils import add, divide, multiply, subtract
from src.string_utils import clean_input, format_currency

print(add(2, 3))
print(subtract(10, 4))
print(multiply(6, 7))
print(divide(10, 2))
print(divide(10, 0))
print(clean_input("  Hello "))
print(format_currency(1234.56))
