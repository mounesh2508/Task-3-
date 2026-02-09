students = {
    "Ram": [80, 90, 85],
    "Ravi": [70, 75, 72],
    "Anu": [88, 92, 90]
}

average_marks = {}

for name, marks in students.items():
    average_marks[name] = sum(marks) / len(marks)

print(average_marks)
