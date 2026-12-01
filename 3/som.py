def sum_of_multiples(n, divisor):
    if n < 1:
        return 0
    current = n if n % divisor == 0 else 0
    return current + sum_of_multiples(n - 1, divisor)


print(sum_of_multiples(20, 3))
