data = [("Ram", 85), ("Ravi", 92), ("Anu", 78)]

sorted_data = sorted(data, key=lambda x: x[1], reverse=True)

print(sorted_data)
