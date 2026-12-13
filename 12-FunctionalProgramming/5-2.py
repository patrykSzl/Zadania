# 5:2 - Program oblicza sumę liczb parzystych z listy przy użyciu funkcji filter(), reduce() oraz wyrażeń lambda.

from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]
even_numbers = filter(lambda x: x % 2 == 0, numbers)
result = reduce(lambda x, y: x + y, even_numbers)

print(f"Sum of even numbers: {result}")
