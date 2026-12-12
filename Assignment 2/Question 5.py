import math


def calculate_unit_price(diameter, price):
    radius = diameter / 2 / 100
    area = math.pi * radius ** 2
    return price / area


def compare_pizzas():
    diameter1 = float(input("Enter the diameter of pizza 1 (cm): "))
    price1 = float(input("Enter the price of pizza 1 (USD): "))
    diameter2 = float(input("Enter the diameter of pizza 2 (cm): "))
    price2 = float(input("Enter the price of pizza 2 (USD): "))

    unit_price1 = calculate_unit_price(diameter1, price1)
    unit_price2 = calculate_unit_price(diameter2, price2)
    print(f"Pizza 1: {unit_price1:.2f} USD/m2")
    print(f"Pizza 2: {unit_price2:.2f} USD/m2")

    if unit_price1 < unit_price2:
        print("Pizza 1 provides better value for money.")
    elif unit_price2 < unit_price1:
        print("Pizza 2 provides better value for money.")
    else:
        print("Both pizzas have the same unit price.")


compare_pizzas()
