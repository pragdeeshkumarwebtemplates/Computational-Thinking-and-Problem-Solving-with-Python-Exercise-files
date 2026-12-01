def count_occurrences(target_rating, *ratings):
    count = 0
    for r in ratings:
        if r == target_rating:
            count += 1
    return count


print(count_occurrences(5, 5, 3, 4, 5, 2, 5))
