def calculate_bill(units, rate=8):
    energy_cost = units * rate
    if units > 300:
        energy_cost += energy_cost * 0.10
    return energy_cost + 50


print("Bill with default rate:", calculate_bill(250))
print("Bill with different rate:", calculate_bill(350, 10))
