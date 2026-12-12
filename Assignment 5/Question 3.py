def read_cities():
    cities = []
    for i in range(5):
        city = input(f"Enter the name of city {i + 1}: ")
        cities.append(city)

    for city in cities:
        print(city)


read_cities()
