students = { "101": {"Name": "Arun", "Python": {"CAT1": 80, "CAT2": 85},  "Java": {"CAT1": 75, "CAT2": 90} },
             "102": {"Name": "Priya","Python": {"CAT1": 92, "CAT2": 95}, "Java": {"CAT1": 88, "CAT2": 91} } }

for k,v in students.items():
    print(f"Roll no.: {k}")
    for m,n in v.items():
        print(f"{m}: {n}")
    print("\n")

print(students["101"]["Python"]["CAT1"])
students["102"]["Python"]["CAT2"] = 96  

students.update({ "103": {"Name": "Sanj", "Python": {"CAT1": 82, "CAT2": 95},  "Java": {"CAT1": 85, "CAT2": 100}}})

print(students)

max_mark = 0
max_stud = ""

for k,v in students.items():
    sume=0
    for x in ["Python", "Java"]:
        for m,n in students[k][x].items():
            sume+=n
            if sume>max_mark:
                max_mark = sume
                max_stud = k
                

    print(f"Total marks of {k} is {sume}")

print(f"{students[max_stud]["Name"]} got the highest marks")
