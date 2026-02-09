n = int(input())
students = []

for _ in range(n):
    students.append(eval(input()))

toppers = {}

for s in students:
    dept = s["dept"]
    if dept not in toppers or s["marks"] > toppers[dept]["marks"]:
        toppers[dept] = s

for dept, student in toppers.items():
    print(dept, "->", student["name"], student["marks"])
