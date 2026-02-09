rows = int(input())
matrix = [list(map(int, input().split())) for _ in range(rows)]

unique = True

for row in matrix:
    if len(row) != len(set(row)):
        unique = False
        break

if unique:
    print("Each row has unique elements")
else:
    print("Duplicate elements found in a row")
