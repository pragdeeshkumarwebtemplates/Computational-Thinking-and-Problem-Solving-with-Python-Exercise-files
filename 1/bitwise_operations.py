a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

is_even = (a & 1) == 0

andd = a & b
orr = a | b
xorr = a ^ b
ls = a << 1
rs = a >> 1

print(andd, orr, xorr, ls, rs)

if is_even:
    print("a is even")
else:
    print("a is odd")

