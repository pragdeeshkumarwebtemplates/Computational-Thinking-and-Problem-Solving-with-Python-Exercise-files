x1 = int(input("Enter the x coordinate of 1st point: "))
y1 = int(input("Enter the y coordinate of 1st point: "))
x2 = int(input("Enter the x coordinate of 2nd point: "))
y2 = int(input("Enter the y coordinate of 2nd point: "))


dist = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
midp_x = (x1+x2)/2
midp_y = (y1+y2)/2

print("The distance between the points: ", dist)
print("Midpoint between the 2 points: (", midp_x, ",", midp_y, ")") 
