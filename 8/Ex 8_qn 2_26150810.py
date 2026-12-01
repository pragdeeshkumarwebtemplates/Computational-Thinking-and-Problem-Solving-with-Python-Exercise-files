import numpy as np
calories = np.array([ 
    [250, 300, 280, 350], 
    [180, 220, 200, 240], 
    [400, 380, 420, 450], 
    [150, 170, 160, 190], 
    [320, 340, 310, 360] 
]) 
print(calories.ndim, calories.shape, calories.dtype)
print(calories[2], calories[:,0:2:1])
r = np.sum(calories, axis=1)
print(r)
print(np.where(r == max(r)), np.where(r == min(r)))
rs = (np.sum(calories, axis=0))
print(rs)
print(rs[rs == max(rs)])
print(calories[r>1200])
print(max(r), np.where(r == max(r)))
