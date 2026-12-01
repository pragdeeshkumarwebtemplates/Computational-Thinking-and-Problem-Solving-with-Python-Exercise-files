d = {
"Chennai": {"temperature": 34.5, "humidity": 70, "rainfall": 12.5},
"Coimbatore": {"temperature": 31.0, "humidity": 65, "rainfall": 8.0},
"Madurai": {"temperature": 36.2, "humidity": 60, "rainfall": 4.5},
"Ooty": {"temperature": 22.5, "humidity": 80, "rainfall": 25.0}
}

for i in d.keys():
    print(f"{i}'s weather details")
    for k,v in d[i].items():
        print(f"{k}: {v}")
    print("\n")

o = input("\nEnter the place's name: ")
t = int(input("Enter the place's temperature: "))
h = int(input("Enter the place's humidity: "))
r = int(input("Enter the place's rainfall: "))


d.update({ o: {"temperature": t, "humidity": h, "rainfall": r}})

user_in1 = input("\nEnter the place name to change its details (Enter the same values if unchanged): ")
t1 = int(input("Enter the place's temperature: "))
h1 = int(input("Enter the place's humidity: "))
r1 = int(input("Enter the place's rainfall: "))

d.update({ o: {"temperature": t1, "humidity": h1, "rainfall": r1}})

tm = d["Chennai"]["temperature"]
tr = d["Chennai"]["rainfall"]

for i in d.keys():
    if d[i]["temperature"] > 33:
        print(i)
    if d[i]["humidity"] > 70:
        print(i)
    if d[i]["temperature"] > tm:
        tm = d[i]["temperature"]
    if d[i]["rainfall"] > tr:
        tr = d[i]["rainfall"]


print(tm, tr)

l = []
lr = []
for i in d.keys():
    l.append(d[i]["temperature"])
    lr.append(d[i]["rainfall"])
    

av = sum(l)/len(l)

print(f"Avg of temps: {av}")

asc = sorted(l)

print(f"Ascending order: {asc}")

su = sum(lr)

print(f"Total of rainfalls: {su}")

