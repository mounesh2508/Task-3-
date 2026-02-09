a = list(map(int, input().split()))
n = len(a)
b = []

for i in range(n - 1):
    if a[i] != a[i + 1]:
        b.append(a[i])
b.append(a[-1])
print(b)
