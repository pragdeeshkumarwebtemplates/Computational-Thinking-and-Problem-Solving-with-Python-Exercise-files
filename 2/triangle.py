a = int(input("Enter the length of 1st side: "))
b = int(input("Enter the length of 2nd side: "))
c = int(input("Enter the length of 3rd side: "))

if a==b==c:
    typeT = "equilateral"
elif a==b or b==c or a==b:
    typeT = "isosceles"
else:
    typeT = "scalene"

if a<b+c or b<a+c or c<a+b :
    print("\n It is ", typeT,  " triangle")
else:
    print("\n It is not a triangle")
