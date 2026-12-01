import numpy as np
consumption = np.array([ 
    [12, 15, 14, 18], 
    [20, 22, 19, 25], 
    [8, 10, 9, 11], 
    [25, 28, 30, 27], 
    [15, 17, 16, 19] 
]) 
print(consumption.ndim, consumption.shape, consumption.dtype)
print(consumption[3], consumption[:, 0:2:])
print(np.vstack([consumption, [18, 20, 22, 24]]))
print(np.column_stack([consumption, [16, 24, 12, 32, 20]]))
print(np.delete(consumption, 2, axis=0))
print(np.where(consumption > 25))
print(np.where(np.any(np.isin(consumption, [10,20,30]), axis=1)))
