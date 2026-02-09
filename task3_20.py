s = input()

result = {
    "alphabets": 0,
    "digits": 0,
    "special_characters": 0
}

for ch in s:
    if ch.isalpha():
        result["alphabets"] += 1
    elif ch.isdigit():
        result["digits"] += 1
    else:
        result["special_characters"] += 1

print(result)
