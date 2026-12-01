def find_lcm_hcf(a, b):
    x, y = abs(a), abs(b) while y != 0:
    x, y = y, x % y hcf = x
    lcm = (abs(a) * abs(b)) // hcf if hcf != 0 else 0 return lcm, hcf

print(find_lcm_hcf(4, 7))
