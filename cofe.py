drinks = ["Coffee", "Americano", "Espresso", "Cappuccino", "Latte"]

try:
    n = int(input())
    print(drinks[n])
except (ValueError, IndexError):
    print("Invalid number")
finally:
    print("Have a good day")