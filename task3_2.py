n=int(input())
a=list(map(int,input().split()))
u=[]
for i in range(n):
    if a.count(i)==1:
        u.append(i)
print(u)
