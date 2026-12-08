def create_acronym(phrase):
    acronym = ""
    for word in phrase.split():
        acronym += word[0].upper()
    return acronym


phrase = input("Enter a phrase: ")
print(create_acronym(phrase))
