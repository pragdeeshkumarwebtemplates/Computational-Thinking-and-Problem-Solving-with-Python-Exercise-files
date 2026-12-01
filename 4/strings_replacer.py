stri = "This is a bad message".strip()

stri_arr = stri.split()

for i in range (0,len(stri_arr)):
    if stri_arr[i] == "bad":
        stri_arr[i] = "***"

print(" ".join(stri_arr))
