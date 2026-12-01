f1 = open("attendance.txt", "r")
f2 = open("attendance_alerts.txt", "w")

r = f1.readlines()
rc = []

for i in r:
    ic = i.strip("\n").split(",")
    rc.append(ic)

gc = 0
wc = 0
lc = 0

for j in rc:
    if int(j[1]) >= 85:
        gc+=1
        j.append("Good")
    elif 85 >= int(j[1]) >= 75:
        wc +=1
        j.append("Warning")
    else:
        lc += 1
        j.append("Low")

for k in rc:
    print(f"{k[0]} : {k[1]} : {k[2]}")

print(gc, wc, lc)

lcl = []

for p in rc:
    if p[2] == "Low":
        lcl.append(p)

for item in lcl:
    stri = ",".join(item)
    f2.write(stri)
    f2.write("\n")

f1.close()
f2.close()

