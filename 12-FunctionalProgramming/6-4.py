# 6:4 - Program oblicza i wyświetla trzecią potęgę liczb od 1 do 20 przy użyciu funkcji map() oraz wyrażenia lambda.

numbers = list(range(1, 21))
third_powers = list(map(lambda x: x ** 3, numbers))

print(third_powers)
