# 4:1 - Program filtruje i wyświetla pracowników, których nazwisko zaczyna się na literę 'J', wykorzystując funkcję filter() i lambda.

employees = [
    "SMITH Lucy", "JONES Janet", "LEE Jerry",
    "JACKSON Peter", "JOHNSON Rick",
    "LEWIS Terry", "CLARKE Robin"
]

emp_J = list(filter(lambda e: e[0] == "J", employees))

for emp in emp_J:
    print(emp)
