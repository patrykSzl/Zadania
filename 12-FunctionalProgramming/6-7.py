# 6:7 - Program oblicza końcową punktację skoczków narciarskich po odrzuceniu skrajnych not przy użyciu map(), sum(), min() i max().

ratings = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

total_points = list(map(lambda scores: sum(scores) - min(scores) - max(scores), ratings))

print(total_points)
