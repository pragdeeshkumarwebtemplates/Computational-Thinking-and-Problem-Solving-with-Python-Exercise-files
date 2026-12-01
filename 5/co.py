xvals = [1, 2, 3]
yvals = [1, 2, 3]

l=[]

for i in xvals:
    for j in yvals:
        co = ()
        r = i+j
        if r%2==0:
            co = (i,j)
        if co!=():
            l.append(co)

print(l)
