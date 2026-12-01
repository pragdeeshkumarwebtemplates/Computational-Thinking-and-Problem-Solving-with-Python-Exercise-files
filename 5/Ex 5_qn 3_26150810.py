user_inp = input("Enter the numbers separated by spaces: ")

num = [int(x) for x in user_inp.split()]

print(num)
print(min(num))
print(max(num))

find_num = int(input("Enter a number to search in the list: "))

inde = None

for i in range(0,len(num)):
    if find_num == num[i]:
        inde = i

if inde==None:
    print("Your number is not found in the list")
else:
    print("The num ", find_num," is present in the index = ", inde)
