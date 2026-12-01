sntc = input("Enter your sentence: ")
vow = 0

for i in range(len(sntc)):
    if sntc[i] in "aeiouAEIOU":
        vow += 1

print("Your sentence contains ", vow, "vowels")
