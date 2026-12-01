workshop1 = ["Arun", "Priya", "Rahul", "Meena"]
workshop2 = ["Priya", "Meena", "Kiran", "Divya"]

in1_not2 = []

for i in workshop1:
    if i not in workshop2:
        in1_not2.append(i)

print(in1_not2)
