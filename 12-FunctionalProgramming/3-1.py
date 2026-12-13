# 3:1 - Program przelicza kwoty transakcji z euro na złote (1 EUR = 4.5 PLN) za pomocą funkcji map() i wyrażenia lambda.

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]
transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

for amount in transactions_in_pln:
    print(f"{amount:.2f}")
