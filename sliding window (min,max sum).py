arr = [2, 1, 5, 1, 3, 2]
k = 3

s = sum(arr[:k])
mc=s
m=s


for i in range(k, len(arr)):
    s = s + arr[i] - arr[i-k]
    m=min(m,s)
for i in range(k, len(arr)):
    s = s + arr[i] - arr[i-k]
    mc=max(mc,s)

print('max:',mc)
print('min:',m)
