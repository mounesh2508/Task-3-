n = int(input())
a = list(map(int, input().split()))

largest = a[0]
second_largest=0
for i in range(n):
    if a[i] > largest:
        second_largest = largest
        largest = a[i]
   

print(second_largest)
