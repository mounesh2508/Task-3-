data = {
    "Ram": "CSE",
    "Ravi": "ECE",
    "Anu": "CSE",
    "Kiran": "EEE"
}

inverted = {}

for student, dept in data.items():
    inverted.setdefault(dept, []).append(student)

print(inverted)
