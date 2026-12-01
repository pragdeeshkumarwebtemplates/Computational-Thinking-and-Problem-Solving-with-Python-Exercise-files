ls = []

for i in range (0, 21):
    if i%2==0 or i%3==0:
        ls.append(i)

print(ls)
print(ls[0])
print(ls[len(ls)-1])
print(ls[0:3])

ask_fornum = int(input("Enter a number: "))
if ask_fornum in ls:
    print(True)
else:
    print(False)


ask_forindex = int(input("Enter a number: "))
if ask_forindex in ls:
    print(ls.index(ask_forindex))
else:
    print("Not present")

ls.append(18)
print(ls)
ls.insert(2, 12)
print(ls)

print(ls.count(12))
ls.remove(2)
print(ls)

rm = ls.pop(len(ls)-1)
print(ls)
print(rm)

print(ls.reverse())
print(ls.sort())
print(ls.sort(reverse=True))
print(min(ls))
print(max(ls))
print(sum(ls))
print(sum(ls)/len(ls))
print(len(ls))

