features = {
    "age": 2,
    "income": 3,
    "experience": 5
}

total = sum(features.values())

normalized = {}

for feature, importance in features.items():
    normalized[feature] = importance / total

print(normalized)
