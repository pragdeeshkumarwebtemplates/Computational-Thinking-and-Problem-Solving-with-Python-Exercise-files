expenses = [
    ("Food", 450),
    ("Transport", 300),
    ("Accommodation", 1500),
    ("Shopping", 800),
    ("Food", 250),
    ("Transport", 200),
    ("Food", 350)
]

print("Expense Records")
for expense in expenses:
    print(expense)

total_expenditure = 0
category_totals = {}

for category, amount in expenses:
    total_expenditure += amount
    if category not in category_totals:
        category_totals[category] = 0
    category_totals[category] += amount

print("Total Expenditure:", total_expenditure)
print("\nCategory-wise Expenditure")
for category, amount in category_totals.items():
    print(category, ":", amount)

highest_category = max(category_totals, key=category_totals.get)
print("Category with highest expenditure:", highest_category, category_totals[highest_category])

search_category = input("Enter an expense category: ").strip().title()
if search_category in category_totals:
    print("Total spent on", search_category, ":", category_totals[search_category])
else:
    print("Category not found")

with open("travel_expenses.txt", "w") as file:
    file.write("Expense Records\n")
    for category, amount in expenses:
        file.write(f"{category}: {amount}\n")
    file.write(f"\nTotal Expenditure: {total_expenditure}\n")
    file.write("\nCategory-wise Expenditure\n")
    for category, amount in category_totals.items():
        file.write(f"{category}: {amount}\n")

with open("travel_expenses.txt", "r") as file:
    print("\nContents of travel_expenses.txt")
    print(file.read())
