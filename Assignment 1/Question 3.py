import math


def calculate_circumference():
    radius = float(input("Enter the radius of a circle: "))
    circumference = 2 * math.pi * radius
    print(f"Circumference of the circle: {circumference:.2f}")


calculate_circumference()
