n = int(input())
data = []

for _ in range(n):
    # input example: {"dept":"CSE","gender":"M"}
    data.append(eval(input()))

summary = {
    "rows": n,
    "unique_values": {}
}

for record in data:
    for key, value in record.items():
        summary["unique_values"].setdefault(key, set()).add(value)

for key in summary["unique_values"]:
    summary["unique_values"][key] = len(summary["unique_values"][key])

print(summary)
