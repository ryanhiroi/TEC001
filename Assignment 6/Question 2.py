def print_season():
    seasons = ("winter", "spring", "summer", "autumn")
    month = int(input("Enter the number of a month (1-12): "))
    if 1 <= month <= 12:
        print(seasons[month % 12 // 3])
    else:
        print("Invalid month")


print_season()
