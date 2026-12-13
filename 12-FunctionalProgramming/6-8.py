# 6:8 - Program filtruje wyniki egzaminu według różnych progów punktowych (70, 40, 30) przy użyciu filter() i funkcji wyższego rzędu min_pts.

def min_pts(limit):
    return lambda pts: pts >= limit

results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

for limit in [70, 40, 30]:
    passed = list(filter(min_pts(limit), results))
    print(f"Min {limit} pts: {passed}")
