n = int(input())
students = []

for _ in range(n):
    students.append(eval(input()))

performance = {}

for s in students:
    index = s["marks"] * 0.7 + s["attendance"] * 0.3
    performance[s["name"]] = index

topper = max(performance, key=performance.get)

print("Performance Index:", performance)
print("Topper:", topper)
