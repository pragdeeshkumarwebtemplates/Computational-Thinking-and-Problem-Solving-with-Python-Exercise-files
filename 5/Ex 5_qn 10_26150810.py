trains = (
    (12601, "Chennai Express", "Bengaluru", "06:00"), 
    (12602, "Coastal Express", "Hyderabad", "08:30"), 
    (12603, "City Express", "Coimbatore", "10:15"), 
    (12604, "Intercity Express", "Madurai", "14:00")
)

print("a) Train Name and Destination of the First Train:")
print("   Train Name:", trains[0][1])
print("   Destination:", trains[0][2])
print()

print("b) Complete Details of the Third Train:")
print("   Details:", trains[2])
print()

print("c) Unpacked Train Details:")
for train in trains:
    number, name, destination, departure = train
    print(f"   Train {number} ({name}) heading to {destination} departs at {departure}.")
print()

print("d) Search by Destination:")
user_destination = input("   Enter a destination to search: ")
found = False
for train in trains:
    if train[2].lower() == user_destination.strip().lower():
        print(f"   Found Train! Number: {train[0]}, Name: {train[1]}, Destination: {train[2]}, Departure: {train[3]}")
        found = True
        break
if not found:
    print(f"   No trains found traveling to '{user_destination}'.")
print()

print("e) Train Numbers of All Trains:")
print("   Train Numbers:", end=" ")
for train in trains:
    print(train[0], end=" ")
print("\n")

print("f) Total Number of Trains:")
print("   Total Trains:", len(trains))
