def read_names():
    names = set()
    name = input("Enter a name (empty to quit): ")
    while name != "":
        if name in names:
            print("Existing name")
        else:
            print("New name")
            names.add(name)
        name = input("Enter a name (empty to quit): ")

    for name in names:
        print(name)


read_names()
