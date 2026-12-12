def calculate_numbers():
    num1 = int(input("Enter the first integer: "))
    num2 = int(input("Enter the second integer: "))
    num3 = int(input("Enter the third integer: "))
    total = num1 + num2 + num3
    product = num1 * num2 * num3
    average = total / 3
    print(f"Sum: {total}")
    print(f"Product: {product}")
    print(f"Average: {average:.2f}")


calculate_numbers()
