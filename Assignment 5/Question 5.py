def remove_uneven(numbers):
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers


numbers = [3, 8, 12, 5, 7, 10, 1, 4]
print(f"Original list: {numbers}")
print(f"Cut-down list: {remove_uneven(numbers)}")
