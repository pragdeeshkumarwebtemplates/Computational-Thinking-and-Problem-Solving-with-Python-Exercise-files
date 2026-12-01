def Find_all():
    f = open("sm.txt", "r")
    r = f.read().lower()
    rs = r.split()
    d = {}
    for i in rs:
        if i not in d.keys():
            d[i] = 1
        elif i in d.keys():
            d[i]+=1
    f.close()
    return d
print(Find_all())
