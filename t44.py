sentence = input().lower().split()

co_occurrence = {}

for i in range(len(sentence) - 1):
    pair = (sentence[i], sentence[i + 1])
    co_occurrence[pair] = co_occurrence.get(pair, 0) + 1

print(co_occurrence)
