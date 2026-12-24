n = int(input("Enter the number of countries: "))

cities = {}

for i in range(n):
    data = input("Enter country and cities: ").split()
    country = data[0]

    for city in data[1:]:
        cities[city] = country

m = int(input("Enter the number of cities to search: "))

for i in range(m):
    city = input("Enter city name to search: ")
    print(cities[city])
