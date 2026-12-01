new_str = ""
stri = "aaabbccccd"
count=0

for i in range(len(stri)):
    count+=1

    if i == len(stri)-1 or stri[i] != stri[i+1]:
        new_str += stri[i] + str(count)
        count= 0

print(new_str)
