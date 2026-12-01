def statistics(*numbers):
    total = 0
    maximum = None
    minimum = None
    count = 0

    for number in numbers:
        total += number
        count += 1
        if maximum is None or number > maximum:
            maximum = number
        if minimum is None or number < minimum:
            minimum = number

    if count == 0:
        return 0, 0, None, None

    average = total / count
    return total, average, maximum, minimum


print(statistics(10, 20, 30, 40, 50))
