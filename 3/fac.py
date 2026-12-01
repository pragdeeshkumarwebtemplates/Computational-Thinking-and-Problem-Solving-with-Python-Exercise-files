def factorial(n):
if n == 0 or n == 1:
return 1
return n * factorial(n - 1) def series_sum(n):
total = 0.0 for i in range(1, n + 1):
total += i / factorial(i) return total
print(series_sum(5))
