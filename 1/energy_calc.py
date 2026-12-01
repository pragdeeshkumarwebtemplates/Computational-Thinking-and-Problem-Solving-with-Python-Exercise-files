m = float(input("Enter the mass of the object(kg): "))
v = float(input("Enter the velocity of the object(m/s): "))
h = float(input("Enter the height of the object from ground(m): "))
g = 9.8

ke = 1/2*m*(v**2)
pe = m*g*h
me = ke + pe

print("Kinetic Energy: ", ke)
print("Potential Energy: ", pe)
print("Mechanical Energy: ", me)
