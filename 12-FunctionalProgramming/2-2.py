# 2:2 - Program sortuje listę imion według ich długości (liczby liter) przy użyciu funkcji sorted() oraz funkcji anonimowej (lambda).

names = [
    'James',
    'Emily',
    'William',
    'Olivia',
    'Benjamin',
    'Sophia',
    'Henry'
]

sorted_names = sorted(names, key=lambda name: len(name))

print("Sorted list:")
for name in sorted_names:
    print(name)
