n = int(input("Enter the number of iterations (n): "))
x = int(input("Enter the value of x: "))

sum_a = 0
for i in range(1, n+1):
    sum_a += 2*i

sum_b = 0
for i in range(1, n+1):
    if i == 1:
        sum_b += 1
    else:
        sum_b += (x**i)/i

sum_c = 0
for i in range (1, n+1):
    term = (x**i)/i
    if i%2 == 0:
        sum_c -= term
    else:
        sum_c += term


print(f"Sum of series a): {sum_a}")
print(f"Sum of series b): {sum_b}")
print(f"Sum of series c): {sum_c}")
