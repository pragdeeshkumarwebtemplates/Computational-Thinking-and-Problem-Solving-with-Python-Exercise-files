salary = float(input("Enter your salary: "))
gen = int(input("Enter 1 if u r male or 2 if u r female: "))

if gen == 1:
    if salary > 12000:
        bonus = 6
        salary *= 1.06
    else:
        bonus = 9
        salary *= 1.09

else:
    if salary > 12000:
        bonus = 12
        salary *= 1.12
    else:
        bonus = 15
        salary *= 1.15

print("\n Your bonus is ", bonus, "% and salary is ", salary)
