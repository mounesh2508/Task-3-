n = int(input())
data = []

for _ in range(n):
    name, score = input().split()
    data.append((name, int(score)))

data.sort(key=lambda x: x[1], reverse=True)

ranks = {}
current_rank = 1
prev_score = None
skip = 0

for i, (name, score) in enumerate(data):
    if score != prev_score:
        current_rank = i + 1
    ranks[name] = current_rank
    prev_score = score

for name, rank in ranks.items():
    print(name, rank)
