# 1:3 - Program przelicza prędkość z metrów na sekundę (m/s) na kilometry na godzinę (km/h) przy użyciu zdefiniowanej funkcji.

def ms_to_kmh(ms):
    return ms * 3.6

for speed in [10, 35]:
    print(f"{speed} m/s = {ms_to_kmh(speed):g} km/h")
