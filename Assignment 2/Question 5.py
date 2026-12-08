import math

def calculate_unit_price(diameter_cm, price_usd):
    radius_m = (diameter_cm / 2) / 100
    area_m2 = math.pi * (radius_m ** 2)
    
    if area_m2 == 0:
        return 0
        
    price_per_sqm = price_usd / area_m2
    return price_per_sqm

def main_pizza_program():
    print("--- Pizza 1 ---")
    d1 = float(input("Enter diameter (cm): "))
    p1 = float(input("Enter price (USD): "))
    
    print("--- Pizza 2 ---")
    d2 = float(input("Enter diameter (cm): "))
    p2 = float(input("Enter price (USD): "))
    
    unit_price_1 = calculate_unit_price(d1, p1)
    unit_price_2 = calculate_unit_price(d2, p2)
    
    print(f"\nPizza 1 unit price: ${unit_price_1:.2f} per sqm")
    print(f"Pizza 2 unit price: ${unit_price_2:.2f} per sqm")
    
    if unit_price_1 < unit_price_2:
        print("Pizza 1 provides better value for money.")
    elif unit_price_2 < unit_price_1:
        print("Pizza 2 provides better value for money.")
    else:
        print("Both pizzas have the same unit price.")

if __name__ == "__main__":
    main_pizza_program()