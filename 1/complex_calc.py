V = complex(input("Enter the V vector(eg. 8+6j): "))
I = complex(input("Enter the I vector(eg. 3-5j): "))

sumc = V + I
diffc = V - I
magn = abs(V)
prod = V * I
Vr = V.real
Vi = V.imag

print("Sum: ", sumc)
print("Difference: ", diffc)
print("Magnitude: ", magn)
print("Product: ", prod)
print("Real: ", Vr, " Imaginary: ", Vi)


