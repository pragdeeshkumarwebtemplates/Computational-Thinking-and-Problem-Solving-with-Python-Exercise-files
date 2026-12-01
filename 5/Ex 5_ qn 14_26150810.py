def rotate_tuple_right(my_tuple, k):
    if not my_tuple:
        return my_tuple
    n = len(my_tuple)
    k = k % n
    return my_tuple[-k:] + my_tuple[:-k]

my_tuple = (1, 2, 3, 4, 5)
k = 2
result = rotate_tuple_right(my_tuple, k)
print(result)
