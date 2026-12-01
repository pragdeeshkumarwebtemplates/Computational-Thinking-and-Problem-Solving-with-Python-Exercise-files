f = open("t1.txt", "r+")
to_apl = ["Hello World\n", "Hi Everyone\n"]
f.writelines(to_apl)
f.seek(0,0)
r = f.read()
print(f"The content inside: \n {r}")
upl = 0
lol = 0
dc = 0
for i in r:
    if i.isupper():
        upl+=1
    elif i.islower():
        lol+=1
    elif i.isdigit():
        dc+=1
print(upl, lol, dc)
