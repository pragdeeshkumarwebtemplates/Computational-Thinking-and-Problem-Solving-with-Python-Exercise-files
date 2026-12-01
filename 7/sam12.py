f1 = open("environment.txt", "r")
f2 = open("environment_alerts.txt", "w")

r = f1.readlines()


water_issues = ["rainfall", "flooding", "lake", "water"]
air_issues = ["air", "pollution", "smoke"]
waste_issues = ["plastic", "waste", "garbage"]
positive_environmental_action = ["improved", "cleanup", "planting", "reduced"]


wi = []
ai = []
wai = []
pea = []

wic = 0
aic = 0
waic = 0
peac = 0

d={

    "Water issue": [],
    "Air issue": [],
    "Waste issue": [],
    "positive_environmental_action": []

}

for i in r:

    i = i.lower()
    
    wib = False
    aib = False
    waib = False
    peab = False

    for j in water_issues:
        if j in i:
            wib = True

    for j in air_issues:
        if j in i:
            aib = True

    for j in waste_issues:
        if j in i:
            waib = True

    for j in positive_environmental_action:
        if j in i:
            peab = True

    if wib:
        wic+=1
        print(f"{i} - Water issue")
        d["Water issue"].append(i)

    if aib:
        aic +=1
        print(f"{i} - Air issue")
        d["Air issue"].append(i)

    if waib:
        waic+=1
        print(f"{i} - Waste issue")
        d["Waste issue"].append(i)

    if peab:
        peac+=1
        print(f"{i} - positive_environmental_action")
        d["positive_environmental_action"].append(i)
        

print(f"Water issue count: {wic}, Air issue count: {aic}, Waste issue count: {waic}, positive_environmental_action: {peac}")

f2.write("\nWater issue:\n")
for i in d["Water issue"]:
    f2.write(i)

f2.write("\nAir issue:\n")
for i in d["Air issue"]:
    f2.write(i)

f2.write("\nWaste issue:\n")
for i in d["Waste issue"]:
    f2.write(i)

        
f1.close()
f2.close()
