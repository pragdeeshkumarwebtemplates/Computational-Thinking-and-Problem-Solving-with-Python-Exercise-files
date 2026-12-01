members = [
    (101, "Arun", 12),
    (102, "Priya", 8),
    (103, "Karthik", 15),
    (104, "Meena", 5),
    (105, "Rahul", 10)
]

print("Member Records")
for member in members:
    print(member)

member_details = {}
for member_id, name, games in members:
    member_details[member_id] = {"Name": name, "Games Played": games}

print("\nMembership Details")
for member_id, details in member_details.items():
    games = details["Games Played"]
    fee = games * 100
    print("Member ID:", member_id, "Name:", details["Name"], "Games Played:", games, "Fee:", fee)

highest_member = max(members, key=lambda member: member[2])
print("\nMember with the most games:", highest_member[1], highest_member[2])

search_id = int(input("Enter a Member ID: "))
if search_id in member_details:
    details = member_details[search_id]
    fee = details["Games Played"] * 100
    print("Member ID:", search_id)
    print("Name:", details["Name"])
    print("Games Played:", details["Games Played"])
    print("Membership Fee:", fee)
else:
    print("Member ID not found")

with open("members.txt", "w") as file:
    for member_id, details in member_details.items():
        fee = details["Games Played"] * 100
        file.write(f"Member ID: {member_id}, Name: {details['Name']}, Games Played: {details['Games Played']}, Membership Fee: {fee}\n")

with open("members.txt", "r") as file:
    print("\nContents of members.txt")
    print(file.read())
