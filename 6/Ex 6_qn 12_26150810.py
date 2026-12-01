festivals = {
    "Pongal": {"activities": ["Kolam", "Folk Dance", "Cooking Contest"], "days": 3, "budget": 25000.0, "location": "Chennai"},
    "Music Festival": {"activities": ["Classical Music", "Light Music", "Dance"], "days": 2, "budget": 18000.0, "location": "Coimbatore"},
    "Food Festival": {"activities": ["Cooking Show", "Food Stalls", "Tasting Event"], "days": 4, "budget": 30000.0, "location": "Madurai"},
    "Book Festival": {"activities": ["Book Exhibition", "Author Talk", "Quiz"], "days": 2, "budget": 12000.0, "location": "Chennai"}
}

for i in festivals.keys():
    print(f"{i}'s details")
    for k, v in festivals[i].items():
        print(f"{k}: {v}")
    print("\n")

f_name = input("\nEnter the festival's name: ")
acts = input("Enter activities separated by commas: ").split(", ")
dur = int(input("Enter the duration (days): "))
bud = float(input("Enter the budget: "))
loc = input("Enter the location: ")

festivals.update({f_name: {"activities": acts, "days": dur, "budget": bud, "location": loc}})

up_name = input("\nEnter the festival name to update its budget and duration: ")
new_dur = int(input("Enter the new duration (days): "))
new_bud = float(input("Enter the new budget: "))

festivals[up_name]["days"] = new_dur
festivals[up_name]["budget"] = new_bud

amount = float(input("\nEnter the budget threshold amount: "))
print(f"Festivals with budget below {amount}:")
for i in festivals.keys():
    if festivals[i]["budget"] < amount:
        print(i)

print("\nRecommended festivals (at least 3 activities and <= 3 days):")
for i in festivals.keys():
    if len(festivals[i]["activities"]) >= 3 and festivals[i]["days"] <= 3:
        print(i)

high_bud_fest = max(festivals, key=lambda x: festivals[x]["budget"])
low_bud_fest = min(festivals, key=lambda x: festivals[x]["budget"])
print(f"\nHighest budget festival: {high_bud_fest} ({festivals[high_bud_fest]['budget']})")
print(f"Lowest budget festival: {low_bud_fest} ({festivals[low_bud_fest]['budget']})")

sorted_festivals = sorted(festivals.keys(), key=lambda x: festivals[x]["budget"])
print("\nFestivals sorted by budget (ascending):", sorted_festivals)

total_budget = sum(festivals[i]["budget"] for i in festivals.keys())
print(f"\nTotal budget of all festivals: {total_budget}")

act_fest = input("\nEnter the festival name to add a new activity: ")
new_act = input("Enter the new activity: ")
festivals[act_fest]["activities"].append(new_act)
print(f"Updated activities for {act_fest}: {festivals[act_fest]['activities']}")

print("\nFestivals conducted in Chennai:")
for i in festivals.keys():
    if festivals[i]["location"] == "Chennai":
        print(i)
