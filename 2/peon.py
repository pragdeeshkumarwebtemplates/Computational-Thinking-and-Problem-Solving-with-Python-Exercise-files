isON = True

even = 0
odd = 0
pos = 0
neg = 0
count = 0

while isON:
    inp = input("Enter the number: ")

    if inp.lower() == "exit":
        isON = False
        break

    num = int(inp)
    
    
    if num % 2 == 0:
        even+=1
    else:
        odd+=1
        
    if num > 0:
        pos+=1
    elif num < 0:
        neg+=1
    count+=1


print("Even nos: ", even)
print("Odd nos: ", odd)
print("Positive nos: ", pos)
print("Negative nos: ", neg)
print("Total nos: ", count)

