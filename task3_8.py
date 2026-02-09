a = [16, 17, 4, 3, 5, 2]
l = []
n=len(a)
for i in range(n):
    if a[i] == max(a[i:]):
        l.append(a[i])

print(l)
