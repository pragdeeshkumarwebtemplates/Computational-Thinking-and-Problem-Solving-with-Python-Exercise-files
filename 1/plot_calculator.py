import math

# Get user selection for the plot shape
type_of_plot = int(input("Enter the type of plot by the number (1.Rectangle, 2.Square, 3.Triangle): "))

match type_of_plot:
    # Rectangle calculations
    case 1:
        a = int(input("Enter the length of the plot: "))
        b = int(input("Enter the breadth of the plot: "))
        per_ans = 2 * (a + b)
        area_ans = a * b
        print("The Perimeter of the plot: ", per_ans)
        print("The Area of the plot: ", area_ans)
        
    # Square calculations
    case 2:
        a = int(input("Enter the length of the plot: "))
        per_ans = 4 * a  # Corrected from 2*a to 4*a for square perimeter
        area_ans = a ** 2
        print("The Perimeter of the plot: ", per_ans)
        print("The Area of the plot: ", area_ans)
        
    # Triangle calculations
    case 3:
        b = int(input("Enter the base of the triangle: "))
        h = int(input("Enter the height of the triangle: "))
        c = b**2 + h**2
        per_ans = b + h + math.sqrt(c)
        area_ans = 1 / 2 * b * h
        print("The Perimeter of the plot: ", per_ans)
        print("The Area of the plot: ", area_ans)
        
    # Error handling for invalid inputs
    case _:
        print("Unknown figure")
