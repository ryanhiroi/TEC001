def print_five_greatest():
    numbers = []
    text = input("Enter a number (empty to quit): ")
    while text != "":
        numbers.append(float(text))
        text = input("Enter a number (empty to quit): ")

    numbers.sort(reverse=True)
    for number in numbers[:5]:
        print(number)


print_five_greatest()
