isON = True

count = 0
tot_amnt = 0
high_amnt = None
low_amnt = None

while isON:
    inp = input("Enter the transaction amount: ")

    if inp.lower() == "exit":
        isON = False
        break

    num = int(inp)
    count+=1
    
    tot_amnt += num

    
    if high_amnt is None or num > high_amnt:
        high_amnt = num
    if low_amnt is None or num < low_amnt:
        low_amnt = num


avg_amnt = tot_amnt/count

print("Total amount: ", tot_amnt)
print("Average amount: ", avg_amnt)
print("Highest amount: ", high_amnt)
print("Lowest amount: ", low_amnt)

