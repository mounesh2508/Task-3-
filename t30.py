nums = list(map(int, input().split()))

result = []

for n in nums:
    result.append((n, n * n))

print(result)
