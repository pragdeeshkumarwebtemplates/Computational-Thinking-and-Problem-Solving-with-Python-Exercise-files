marks = [ 
    [78, 85, 91], 
    [62, 74, 69], 
    [88, 92, 95], 
    [45, 67, 58], 
    [90, 81, 87] 
]

count = 1

for i in marks:
    print("Marks obtained by student",count, "=", i)
    print("Sum of the marks obtained by student",count, "=", sum(i))
    print("Average of the marks obtained by student",count, "=", sum(i)/len(i),"\n")
    count+=1
