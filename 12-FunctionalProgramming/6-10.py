# 6:10 - Program tworzy wykres słupkowy temperatur w wybranych miastach z użyciem bibliotek matplotlib oraz funkcji map().

import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

cities = list(map(lambda item: item[0], temperatures.items()))
temps = list(map(lambda item: item[1], temperatures.items()))

plt.bar(cities, temps)
plt.title("Temperatures Recorded in Cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.show()
