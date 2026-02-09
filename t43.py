n = int(input())
records = []

for _ in range(n):
    # input example: {"id":1,"name":"A","dept":"CSE"}
    records.append(eval(input()))

seen = set()
duplicates = []

for record in records:
    record_tuple = tuple(sorted(record.items()))
    if record_tuple in seen:
        duplicates.append(record)
    else:
        seen.add(record_tuple)

print("Duplicate Records:")
for d in duplicates:
    print(d)
