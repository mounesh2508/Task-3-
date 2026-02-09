n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
k=int(input())
count=0
for i in range (n):
    if a[i]+b[i]==k and a[i]<b[i]:
        count+=1
print(count)
