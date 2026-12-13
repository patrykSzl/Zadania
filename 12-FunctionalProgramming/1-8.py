# 1:8 - Program zwraca inicjały (pierwsze litery imienia i nazwiska) za pomocą funkcji anonimowej (lambda).

initials = lambda name, surname: f"{name[0].upper()}.{surname[0].upper()}."

print(initials("Jan", "Kowalski"))
print(initials("Anna", "Nowak"))
