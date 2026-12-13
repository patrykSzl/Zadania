# 4:2 - Program filtruje i wyświetla prędkości pojazdów przekraczające dozwolone 50 km/h przy użyciu funkcji filter() i lambda.

recorded_speeds = [48, 47, 54, 50, 42, 68, 39, 46]
too_high = list(filter(lambda speed: speed > 50, recorded_speeds))

print(f"Recorded values: {','.join(map(str, recorded_speeds))}")
print(f"Speed too high: {','.join(map(str, too_high))}")
