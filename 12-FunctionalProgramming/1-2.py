# 1:2 - Program oblicza średnią arytmetyczną dwóch liczb całkowitych podanych z klawiatury za pomocą funkcji anonimowej (lambda).

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

mean = lambda x, y: (x + y) / 2

result = mean(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
