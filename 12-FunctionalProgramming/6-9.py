# 6:9 - Program wyświetla nazwy miast, w których odnotowano dodatnią temperaturę, wykorzystując funkcję filter() i wyrażenie lambda.

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

positive_cities = list(filter(lambda city: temperatures[city] > 0, temperatures))

print(f"Cities with positive temperatures: {' '.join(positive_cities)}")
