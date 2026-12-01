def decimal_to_binary(n):
    if n == 0:
        return ""
    return decimal_to_binary(n // 2) + str(n % 2)

def get_binary(n):
    if n == 0:
        return "0"
    return decimal_to_binary(n)

print(get_binary(25))
