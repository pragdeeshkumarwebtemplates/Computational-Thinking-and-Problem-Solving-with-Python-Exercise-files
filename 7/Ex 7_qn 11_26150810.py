import re

f1 = open("attendance.txt", "r")
f2 = open("attendance_alerts.txt", "w")

content = f1.read()
f1.close()

tokens = re.split(r'[\s,]+', content.strip())

good_count = 0
warning_count = 0
low_count = 0
low_alerts = []

for i in range(0, len(tokens) - 1, 2):
    name = tokens[i]
    percentage = int(tokens[i+1])
    
    if percentage >= 85:
        category = "Good"
        good_count += 1
    elif percentage >= 75:
        category = "Warning"
        warning_count += 1
    else:
        category = "Low Attendance"
        low_count += 1
        low_alerts.append(f"{name},{percentage}\n")
        
    print(f"Name: {name} | Percentage: {percentage}% | Category: {category}")

f2.writelines(low_alerts)
f2.close()

print("\n--- Attendance Summary ---")
print(f"Good: {good_count}")
print(f"Warning: {warning_count}")
print(f"Low Attendance: {low_count}")
