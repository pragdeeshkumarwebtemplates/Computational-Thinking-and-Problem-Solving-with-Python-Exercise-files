import keyword as kw
f = open("code.txt", "r")
r = f.read()
rs = r.split()
for i in rs:
    if kw.iskeyword(i):
        print(i)
f.close()
