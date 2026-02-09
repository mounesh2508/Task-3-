a = [[45,35,10,4],
     [17,56,58,3],
     [90,93,56,5]]

rows = len(a)
cols = len(a[0])

for j in range(cols):
    sum = 0
    for i in range(rows):
        sum += a[i][j]
    print(sum)
