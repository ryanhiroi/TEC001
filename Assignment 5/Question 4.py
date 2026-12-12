def sum_list(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


numbers = [3, 7, 12, 5, 8]
print(sum_list(numbers))
