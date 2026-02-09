n = int(input())
records = []

for _ in range(n):
    records.append(eval(input()))   # input like {"id":1,"name":"A"}

keys = set(records[0].keys())
consistent = True

for record in records:
    if set(record.keys()) != keys:
        consistent = False
        break

if consistent:
    print("Consistent")
else:
    print("Inconsistent")
