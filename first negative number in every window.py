l = [3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
k = 3

t = []
r = []
i = 0
j = 0

while j < len(l):

    if l[j] < 0:
        t.append(l[j])

    if j-i+1 < k:
        j += 1

    elif j-i+1 == k:

        if len(t) != 0:
            r.append(t[0])
        else:
            r.append(0)

        if len(t) != 0 and t[0] == l[i]:
            t.pop(0)

        i += 1
        j += 1

print(r)
