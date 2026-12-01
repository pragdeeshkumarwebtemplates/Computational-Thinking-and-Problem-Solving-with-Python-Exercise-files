stri = "Learning #Python and #AI at #SNUChennai"

stri_arr = stri.strip().split()

for i in range (0,len(stri_arr)):
    if stri_arr[i].startswith("#"):
        print(stri_arr[i])
