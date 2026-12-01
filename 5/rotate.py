my_tuple = (1, 2, 3, 4, 5)

k=2
n=len(my_tuple)

if k>len(my_tuple):
    k=k%len(my_tuple)

print(my_tuple[n-k:]+my_tuple[:n-k])
