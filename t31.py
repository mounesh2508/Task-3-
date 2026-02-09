n = int(input())
vocabulary = set()

for _ in range(n):
    sentence = input().lower()
    words = sentence.split()
    vocabulary.update(words)

print(vocabulary)
