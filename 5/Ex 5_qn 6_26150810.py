user_in1 = ""
L1 = []
count = 1

while( user_in1 != "exit" ):
    user_in1 = input(f"Enter the numbers with a space, to be in the row {count}:")
    count+=1
    if user_in1 != "exit":
        l1 = [int(x) for x in user_in1.split()]
        L1.append(l1)

print(L1)

user_in2 = ""
L2 = []
count = 1

while( user_in2 != "exit" ):
    user_in2 = input(f"Enter the numbers with a space, to be in the row {count}:")
    count+=1
    if user_in2 != "exit":
        l2 = [int(x) for x in user_in2.split()]
        L2.append(l2)

print(L2)

#Checking the matrices
row_c = col_c = False

if len(L1)==len(L2):
    row_c = True
else:
    print("The matrices cannot undergo operations")

if row_c:
    for i in range(0, len(L1)):
        if len(L1[i]) == len(L2[i]):
                   col_c = True
        else:
            col_c = False

if row_c and col_c:
    print("The matrices can undergo operations")

    #Adding matrices
    res_add = []
    for i in range(0,len(L1)):
        r_sum = []
        for j in range(0,len(L1[i])):
            la = L1[i][j]+L2[i][j]
            r_sum.append(la)
        res_add.append(r_sum)

    print(res_add)
    
else:
    print("The matrices cannot undergo operations")
                   
        
    
