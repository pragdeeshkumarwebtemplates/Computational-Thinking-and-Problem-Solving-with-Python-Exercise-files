t = (10, 20, 30, 40, 50, 60, 70)
te = ()
to = ()

for i in range(len(t)):
    if i%2 != 0:
        te += (t[i],)
    else:
        to += (t[i],)

tt = ((to), (te))

print(tt)
