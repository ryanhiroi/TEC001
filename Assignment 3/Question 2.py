def convert_inches_to_cm():
    inches = float(input("Enter inches (negative to quit): "))
    while inches >= 0:
        centimeters = inches * 2.54
        print(f"{inches} inches = {centimeters:.2f} cm")
        inches = float(input("Enter inches (negative to quit): "))
    print("Program ended.")


convert_inches_to_cm()
