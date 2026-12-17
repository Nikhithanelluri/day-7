a=list(map(int,input().split(',')))
for k in range(0,len(a)):
    c=0
    for i in range (0,len(a)-1-k):
        if a[i]>a[i+1]:
            a[i],a[i+1]=a[i+1],a[i]
            c=1
            
    if c==0:
            break
print(a)
