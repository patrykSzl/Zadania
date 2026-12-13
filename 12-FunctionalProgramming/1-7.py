# 1:7 - Program sprawdza, czy podana liczba jest parzysta, wykorzystując funkcję anonimową (lambda).

is_even = lambda number: number % 2 == 0

for num in [4, 7, 12, 15]:
    print(f"Is {num} even? {is_even(num)}")
