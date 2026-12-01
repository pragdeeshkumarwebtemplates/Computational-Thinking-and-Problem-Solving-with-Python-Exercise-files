mark1 = float(input("Enter the 1st subject mark: "))
mark2 = float(input("Enter the 2nd subject mark: "))
mark3 = float(input("Enter the 3rd subject mark: "))
mark4 = float(input("Enter the 4th subject mark: "))

total = mark1 + mark2 + mark3 + mark4
perc = total/400*100

if perc >= 90:
    grade = "A"

elif 80 <= perc < 90:
    grade = "B"

elif 70 <= perc < 80:
    grade = "C"

elif 60 <= perc < 70:
    grade = "D"

elif perc < 60:
    grade = "F"


print("\nThe marks and percentage: ", total, "&", perc)
print("Your grade: ", grade)
