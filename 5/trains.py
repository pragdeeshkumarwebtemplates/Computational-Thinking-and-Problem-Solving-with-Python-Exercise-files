trains = (
(12601, "Chennai Express", "Bengaluru", "06:00"),
(12602, "Coastal Express", "Hyderabad", "08:30"),
(12603, "City Express", "Coimbatore", "10:15"),
(12604, "Intercity Express", "Madurai", "14:00")
)

print("Train details: ")
for i in range(len(trains)):
    train_no = trains[i][0]
    train_name = trains[i][1]
    train_des = trains[i][2]
    train_ti = trains[i][3]

    print(f"\n No.: {train_no}\n Name: {train_name}\n Destination: {train_des}\n Timing: {train_ti}")

print("\n\nTrain no.s: ")
c=1
for i in trains:
    print(f"{c}. {i[0]}")
    c+=1

print(f"Total trains: {len(trains)}")

user_in = input("\n\nEnter the destination name: ")

for i in range(len(trains)):
    if user_in in trains[i]:
        train_no = trains[i][0]
        train_name = trains[i][1]
        train_des = trains[i][2]
        train_ti = trains[i][3]

        print(f"Train details \n No.: {train_no}\n Name: {train_name}\n Destination: {train_des}\n Timing: {train_ti}")

