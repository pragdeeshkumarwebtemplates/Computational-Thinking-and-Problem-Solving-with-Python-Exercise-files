import cmath

a = 2
b = 5
c = 7

disc = b**2 - (4*a*c)

root1 = (-b + cmath.sqrt(disc))/(2*a)
root2 = (-b - cmath.sqrt(disc))/(2*a)

print(f"Discriminant: {disc}")
print(f"The roots of eqn:  {root1}, {root2}",)
