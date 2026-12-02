totalCities = int(input())
cities = []

for i in range(totalCities):
    data = input().split()
    name = data[0]
    latitude = float(data[1])
    longitude = float(data[2])
    cities.append((name, latitude, longitude))

for i in range(len(cities)):
    print(f"{cities[i][0]} : lintang {cities[i][1]}, bujur {cities[i][2]}")

print(f"Tujuan pertama : {cities[0]}")