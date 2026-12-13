# 5:1 - Program sumuje elementy listy za pomocą funkcji reduce() oraz funkcji anonimowej (lambda).

from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda x, y: x + y, numbers)
print(result)
