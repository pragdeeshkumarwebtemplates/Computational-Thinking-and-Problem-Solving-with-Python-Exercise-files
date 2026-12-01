f1 = open("reviews.txt", "r")
f2 = open("sentiment_report.txt", "w")

pk = ["excellent", "good", "great", "fast", "easy", "happy"]
nk = ["bad", "poor", "slow", "expensive", "disappointing", "worst"]

pos_reviews_count = 0
neg_reviews_count = 0
neu_reviews_count = 0

r = f1.readlines()

d = {}

for i in r:

    pr = False
    nr = False

    i = i.strip("\n")
    
    for j in pk:
        if j in i:
            pr = True
            

    for k in nk:
        if k in i:
            nr = True
            

    if pr == True:
        pos_reviews_count += 1
        d[i] = "pos"
    elif nr == True:
        neg_reviews_count += 1
        d[i] = "neg"
    else:
        neu_reviews_count += 1
        d[i] = "neut"

l=[]

for k,v in d.items():
    l.append([k,v])

if pos_reviews_count > neg_reviews_count:
    print("Review Summary: positive")
elif pos_reviews_count < neg_reviews_count:
    print("Review Summary: negative")
else:
    print("Review Summary: neutral")

for p in l:
    f2.write(" : ".join(p))
    f2.write("\n")

f1.close()
f2.close()
