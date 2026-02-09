a=list(map(int,input().split()))
k=int(input())
i=k%len(a)
r=a[-k:]+a[:-k]
print(r)