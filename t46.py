expected_vocab = set(input().split())
n = int(input())

documents = []
for _ in range(n):
    documents.append(input().lower())

used_words = set()

for doc in documents:
    used_words.update(doc.split())

covered = expected_vocab & used_words
missing = expected_vocab - used_words

coverage_percentage = (len(covered) / len(expected_vocab)) * 100

print("Coverage Percentage:", coverage_percentage)
print("Missing Words:", missing)
