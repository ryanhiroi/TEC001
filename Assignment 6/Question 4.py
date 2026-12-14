def word_frequency(text, word):
    counts = {}
    for item in text.lower().split():
        item = item.strip(".,!?;:\"'()")
        counts[item] = counts.get(item, 0) + 1
    return counts.get(word.lower(), 0)


text = input("Enter a text: ")
word = input("Enter a word: ")
print(word_frequency(text, word))
