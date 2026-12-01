import numpy as np
revenue = np.array([ 
    [5000, 6500, 7000], 
    [4500, 5500, 6000], 
    [8000, 8500, 9000], 
    [3000, 4000, 4500] 
])
print(revenue.ndim, revenue.shape, revenue.size, revenue.dtype)
print(revenue[2])
print(revenue[:,1])
print(revenue + 500)
print(revenue[:,0] - revenue[:,2])
print(revenue[revenue > 6000])
print(np.where(revenue>6000))
print(np.where((revenue[:,1] - revenue[:,0]) > 1000))
s = np.sum(revenue, axis=1)
print(s)
print(np.where(s == max(s)), revenue[s == max(s)])
