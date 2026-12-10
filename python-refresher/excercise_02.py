names = ["Ana", "Ben", "Cho"]
scores = [92, 78, 85]

for name, score in zip(names, scores):
    result = "pass" if score >= 80 else "fail"
    print(f"{name}: {score} ({result})")