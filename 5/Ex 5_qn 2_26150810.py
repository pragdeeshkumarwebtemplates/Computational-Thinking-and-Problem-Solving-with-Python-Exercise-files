products = [101, 102, 103, 101, 104, 102, 105, 101]
new_ls = []

for i in products:
    if i not in new_ls:
        new_ls.append(i)

print(new_ls)
