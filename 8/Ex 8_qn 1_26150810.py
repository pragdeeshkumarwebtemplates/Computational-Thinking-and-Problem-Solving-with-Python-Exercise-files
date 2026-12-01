import numpy as np

sales = np.array([120, 85, 150, 60, 120, 200]) 

print(np.ndim(sales))
print(np.shape(sales))
print(np.size(sales))

print(np.argsort(sales))

print(sales[0:3:], sales[-1:-3:-1])

print(len(sales))
print(max(sales) - min(sales))

sales.sort()
print(sales)

print(sales[::-1])

print(np.unique(sales))

print(sales[sales>100])

print(np.where(sales<100))
print(np.where(sales == max(sales)))
print(np.where(sales == min(sales)))


