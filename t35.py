data = {
    "a": 10,
    "b": 25,
    "c": 15
}

highest_key = max(data, key=data.get)

print(highest_key)
