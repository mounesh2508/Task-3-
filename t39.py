nums = list(map(int, input().split()))
k = int(input())

freq = {}

for n in nums:
    freq[n] = freq.get(n, 0) + 1

sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)

top_k = [item[0] for item in sorted_items[:k]]

print(top_k)
