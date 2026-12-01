def get_matrix():
    L = []
    user_in = ""
    count = 1
    while(user_in!="exit"):
            user_in = input(f"Enter the numbers of row {count} leaving spaces[type exit to exit]: ")
            l=[]
            if user_in!="exit":
                l = [int(x) for x in user_in.split()]
                L.append(l)
            count+=1
    print(L)
    return L

L1 = get_matrix()
L2 = get_matrix()

rows1 = len(L1)
cols1 = len(L1[0])
rows2 = len(L2)
cols2 = len(L2[0])

def add_matrix():
    La=[]
    for i in range(len(L1)):
        la=[]
        for j in range(len(L1[i])):
            sum_n = L1[i][j]+L2[i][j]
            la.append(sum_n)
        La.append(la)
    print("Sum of the matrices = ", La)
    return La

add_matrix()

def mult_matrix():
    if cols1 == rows2:
        Lm=[[0 for _ in range(cols2)] for _ in range(rows1)]
        for i in range(rows1):
            for j in range(cols2):
                for k in range(rows2):
                    Lm[i][j] += L1[i][k]*L2[k][j]
        print(Lm)
        return Lm
        
    else:
        print("Matrices cannot be multiplied")

mult_matrix()

def trans_matrix():
    Lt = [[0 for _ in range(rows1)] for _ in range(cols1)]
    for i in range(rows1):
        for j in range(cols1):
            Lt[j][i] = L1[i][j]

    print(Lt)
    return Lt
    

trans_matrix()
                
