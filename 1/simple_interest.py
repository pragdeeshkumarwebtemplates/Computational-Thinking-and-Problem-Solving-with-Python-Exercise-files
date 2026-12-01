p = float(input("Enter the principal amount: "))
n = float(input("Enter the number of years: "))
r = float(input("Enter the rate of interest: "))

SI = (p*n*r)/100
MA = p + SI

print("\nSimple Interest: ",SI)
print("Maturity Amount: ",MA)
