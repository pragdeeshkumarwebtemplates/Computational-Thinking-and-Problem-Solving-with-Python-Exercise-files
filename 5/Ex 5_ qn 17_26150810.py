def collapse_duplicates(t):
    if not t:
        return ()
    result = [t[0]]
    for item in t[1:]:
        if item != result[-1]:
            result.append(item)
    return tuple(result)

my_tuple = (1, 1, 2, 3, 3, 3, 4, 2, 2)
print(collapse_duplicates(my_tuple))
