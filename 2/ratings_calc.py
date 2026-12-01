isON = True

count = 0
tot_ratings = 0
f_ratings = 0
p_ratings = 0
g_ratings = 0

while isON:
    inp = input("Enter the ratings (1-5): ")

    if inp.lower() == "exit":
        isON = False
        break

    num = int(inp)
    count+=1

    if num>5:
        print("Invalid rating")
    
    tot_ratings += num

    if num == 5:
        f_ratings += 1
    elif num < 3:
        p_ratings += 1
    if num >= 4:
        g_ratings += 1



avg_ratings = tot_ratings/count
g_per = g_ratings/count*100

print("Total no. of ratings: ", count)
print("Average ratings: ", avg_ratings)
print("Poor services: ", p_ratings)
print("Good services: ", g_ratings)
print("5-Rating services: ", f_ratings)


