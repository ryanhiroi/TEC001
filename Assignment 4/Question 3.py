import re


def sum_numbers(paragraph):
    total = 0
    for number in re.findall(r"\d+", paragraph):
        total += int(number)
    return total


paragraph = input("Enter a paragraph: ")
print(sum_numbers(paragraph))
