patients = {
    1001: ("Arun Kumar", 35, "Cardiology", 500),
    1002: ("Priya Sharma", 28, "Neurology", 600),
    1003: ("Karthik Raj", 45, "Orthopaedics", 400),
    1004: ("Meena Devi", 32, "Cardiology", 500),
    1005: ("Rahul Kumar", 50, "Neurology", 600)
}

print("Patient Records")
for patient_id, details in patients.items():
    print(patient_id, details)

department = input("Enter a department to display its patients: ").strip().title()
found_department = False
for patient_id, details in patients.items():
    if details[2].lower() == department.lower():
        print(patient_id, details)
        found_department = True
if not found_department:
    print("No patients found in this department")

total_fees = sum(details[3] for details in patients.values())
highest_fee_id = max(patients, key=lambda patient_id: patients[patient_id][3])
print("Total Consultation Fees:", total_fees)
print("Patient paying the highest fee:", patients[highest_fee_id][0], patients[highest_fee_id][3])

search_id = int(input("Enter a Patient ID: "))
if search_id in patients:
    print(search_id, patients[search_id])
else:
    print("Patient ID not found")

new_id = int(input("Enter the new Patient ID: "))
new_name = input("Enter the patient name: ")
new_age = int(input("Enter the patient age: "))
new_department = input("Enter the department: ").strip().title()
new_fee = float(input("Enter the consultation fee: "))
patients[new_id] = (new_name, new_age, new_department, new_fee)

with open("patient_records.txt", "w") as file:
    for patient_id, details in patients.items():
        file.write(f"{patient_id}: {details}\n")

with open("patient_records.txt", "r") as file:
    print("\nContents of patient_records.txt")
    print(file.read())

report_department = input("Enter a department for the report: ").strip().title()
with open("department_report.txt", "w") as file:
    for patient_id, details in patients.items():
        if details[2].lower() == report_department.lower():
            file.write(f"{patient_id}: {details}\n")

with open("department_report.txt", "r") as file:
    print("\nContents of department_report.txt")
    print(file.read())
