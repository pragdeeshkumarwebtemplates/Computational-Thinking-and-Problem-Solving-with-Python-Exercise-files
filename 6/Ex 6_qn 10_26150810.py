student_marks = {
"Arun": 85, "Priya": 92, "Kavin": 85, "Meena": 78, "Divya": 92, "Rahul": 88
}

user_in = int(input("Enter the mark: "))

print(f"\nStudents those who got {user_in} marks: ")
for k,v in student_marks.items():
    if user_in == v:
        print(k)

vv = student_marks.values()
if user_in not in vv:
    print("No students got this mark")
