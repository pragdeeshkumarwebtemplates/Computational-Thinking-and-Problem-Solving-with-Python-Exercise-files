t = (1, 1, 2, 3, 3, 3, 4, 2, 2)

tr=[]

for i in t:
    if i not in tr:
        tr.append(i)

trt = tuple(tr)
print(trt)
