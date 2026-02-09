names = ["Ram", "Ravi", "Sita"]
marks = [85, 92, 78]

students = sorted(zip(names, marks), key=lambda x: x[1], reverse=True)

for i, (name, _) in enumerate(students, start=1):
    print(name, "Rank:", i)
