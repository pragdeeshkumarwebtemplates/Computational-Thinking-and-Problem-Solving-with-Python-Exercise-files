import numpy as np
aqi = np.array([ 
    [85, 92, 110, 95, 105], 
    [120, 135, 128, 140, 132], 
    [65, 70, 75, 68, 72], 
    [155, 160, 148, 170, 165] 
])
print(aqi.ndim, aqi.shape, aqi.size)
print(aqi[1], aqi[:,3])
print(np.where(aqi > 150))
print(aqi[np.any(aqi > 150, axis=1)])
print(np.where(aqi == np.max(aqi)))
print(aqi[np.any(np.max(aqi))])
print(np.sum( aqi>100, axis=1))
