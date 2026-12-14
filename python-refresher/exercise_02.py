# Exercise 2: print each name with its score and pass/fail (>= 80).
# Idioms: zip() to walk two lists side by side, the conditional
# expression (a if cond else b, like Java's ?:), and f-strings.

names = ["Ana", "Ben", "Cho"]
scores = [92, 78, 85]

for name, score in zip(names, scores):
    result = "pass" if score >= 80 else "fail"
    print(f"{name}: {score} ({result})")