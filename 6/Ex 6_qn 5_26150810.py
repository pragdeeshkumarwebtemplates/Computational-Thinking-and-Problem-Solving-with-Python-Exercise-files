branch1={"Rice":20,"Sugar":15,"Oil":10} 
branch2 = {"Rice": 12, "Sugar": 8, "Wheat": 18}

branch3 = branch2.copy()

for k in branch1.keys():
    if k in branch2:
        branch3[k] = branch1[k] + branch2[k]
    else:
        branch3.update({k: branch1[k]})

for k,v in branch3.items():
    print(f"Item: {k}, Quantity: {v}")
