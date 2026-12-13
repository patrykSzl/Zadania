# 6:14 - Program oblicza procent nieprawidłowo napełnionych butelek przy użyciu funkcji filter() oraz funkcji wyższego rzędu.

def is_incorrect(capacity, tolerance_pct):
    margin = capacity * (tolerance_pct / 100)
    min_vol = capacity - margin
    max_vol = capacity + margin
    return lambda volume: volume < min_vol or volume > max_vol

capacity = 500
tolerance = 2
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

incorrect_bottles = list(filter(is_incorrect(capacity, tolerance), bottles))
incorrect_pct = (len(incorrect_bottles) / len(bottles)) * 100

print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {tolerance}%")
print(f"Filled bottles:     {','.join(map(str, bottles))}")
print(f"Incorrectly filled: {incorrect_pct:.0f}%")
