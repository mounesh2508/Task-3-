n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

primary_sum = 0
secondary_sum = 0

for i in range(n):
    primary_sum += matrix[i][i]
    secondary_sum += matrix[i][n - i - 1]

print("Primary diagonal sum:", primary_sum)
print("Secondary diagonal sum:", secondary_sum)
