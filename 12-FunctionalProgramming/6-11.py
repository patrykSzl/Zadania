# 6:11 - Program filtruje i wyświetla studentów, którzy uzyskali wynik testu w przedziale od 50 do 70 punktów, używając filter() i lambda.

test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}
]

filtered_students = list(filter(lambda s: 50 <= s["result"] <= 70, test_results))

for student in filtered_students:
    print(f"{student['name']}: {student['result']}")
