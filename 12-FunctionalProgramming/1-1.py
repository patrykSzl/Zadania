# 1:1 - Program definiuje funkcję obliczającą średnią arytmetyczną dwóch liczb całkowitych podanych z klawiatury.

def mean(x, y):
    return (x + y) / 2

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

result = mean(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
