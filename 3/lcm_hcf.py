def hcf_recursive(a, b):
    a, b = abs(a), abs(b) if b == 0:
    return a
    return hcf_recursive(b, a % b)

def lcm_hcf_recursive(a, b):
    hcf = hcf_recursive(a, b)
    lcm = (abs(a) * abs(b)) // hcf if hcf != 0 else 0
    return lcm, hcf

print(lcm_hcf_recursive(2, 4))
