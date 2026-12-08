def get_middle_characters(text):
    middle = len(text) // 2
    if len(text) % 2 == 0:
        return text[middle - 1:middle + 1]
    return text[middle]


text = input("Enter a string: ")
print(get_middle_characters(text))
