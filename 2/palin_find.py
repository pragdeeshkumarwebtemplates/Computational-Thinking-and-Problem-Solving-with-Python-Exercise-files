a = int(input("Enter the number: "))

og = a
b=0
while a > 0:
    b = b*10 + a%10
    a = a//10

if og==b:
    print("The number", og, " is a palindrome")
else:
    print("The number", og, " is not a palindrome")
