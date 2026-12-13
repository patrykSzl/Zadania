# 3:2 - Program oblicza i wyświetla liczbę liter w każdym słowie podanego zdania przy użyciu funkcji map(), split() i lambda.

sentence = 'I completely agree with you'
result = list(map(lambda word: len(word), sentence.split()))

print(f"Text: {sentence}")
print(f"No. of letters in words: {result}")
