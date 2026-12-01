xvals = [1, 2, 3]
yvals = [1, 2, 3]

coordinates = [(x, y) for x in xvals for y in yvals if (x + y) % 2 == 0]

print(coordinates)
