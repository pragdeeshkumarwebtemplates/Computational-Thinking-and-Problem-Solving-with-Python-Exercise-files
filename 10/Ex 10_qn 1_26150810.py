import sys

if len(sys.argv) != 6:
    print("Usage: python program.py <name> <register_number> <mark1> <mark2> <mark3>")
else:
    name = sys.argv[1]
    register_number = sys.argv[2]
    mark1 = float(sys.argv[3])
    mark2 = float(sys.argv[4])
    mark3 = float(sys.argv[5])

    total = mark1 + mark2 + mark3
    average = total / 3

    if mark1 >= 40 and mark2 >= 40 and mark3 >= 40:
        result = "Passed"
    else:
        result = "Failed"

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "F"

    print("Student Examination Result")
    print("Name:", name)
    print("Register Number:", register_number)
    print("Marks:", mark1, mark2, mark3)
    print("Total:", total)
    print("Average:", average)
    print("Result:", result)
    print("Grade:", grade)
