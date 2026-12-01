course_code = "25IT1731".strip().upper()

if len(course_code) == 8 and course_code[0:2].isdigit() and course_code[2:4].isalpha() and course_code[4:8].isdigit() :
    print("Valid Course Code")

    yr = course_code[0:2]
    dept = course_code[2:4]
    no = course_code[4:8]

    print("Year/batch: ", yr)
    print("Department: ", dept)
    print("Course number: ", no)
    print("Course registration details verified successfully.")
    
else:
    print("Invalid Course Code")
