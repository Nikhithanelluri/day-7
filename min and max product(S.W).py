a=list(map(int,input().split(',')))
k=int(input())
p=1
for i in range(k):
    p=p*a[i]
mc=p
m=p
for i in range(k,len(a)):
    p=p//a[i-k]
    p=p*a[i]
    mc=max(mc,p)
    m=min(m,p)
print('Max',mc)
print('Min',m)
