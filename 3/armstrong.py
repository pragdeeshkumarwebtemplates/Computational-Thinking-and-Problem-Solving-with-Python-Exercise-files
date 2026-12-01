def count(n):
    n = abs(n)
    digits = 0
    if n == 0:
        return 1
    while n > 0:
        digits += 1
        n //= 10
    return digits


def is_armstrong(n):
    digits = count(n)
    original = n
    number = abs(n)
    total = 0

    while number > 0:
        digit = number % 10
        total += digit ** digits
        number //= 10

    return total == original


number = int(input("Enter a number: "))
if is_armstrong(number):
    print(number, "is an Armstrong number")
else:
    print(number, "is not an Armstrong number")
