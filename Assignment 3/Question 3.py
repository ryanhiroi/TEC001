def find_smallest_and_largest():
    smallest = None
    largest = None
    text = input("Enter a number (empty to quit): ")
    while text != "":
        number = float(text)
        if smallest is None or number < smallest:
            smallest = number
        if largest is None or number > largest:
            largest = number
        text = input("Enter a number (empty to quit): ")

    if smallest is None:
        print("No numbers entered.")
    else:
        print(f"Smallest: {smallest}")
        print(f"Largest: {largest}")


find_smallest_and_largest()
