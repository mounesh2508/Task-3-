dict1 = {'a': 2, 'b': 3}
dict2 = {'a': 4, 'b': 1}

merged = {}

for key in dict1:
    merged[key] = dict1[key] + dict2[key]

print(merged)
