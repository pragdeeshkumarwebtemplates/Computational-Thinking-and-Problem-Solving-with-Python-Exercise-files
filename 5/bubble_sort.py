marks=[99,21,60,45]

for i in range(len(marks)):
    for j in range(0, len(marks) - i -1):
        if marks[j]>marks[j+1]:
            marks[j],marks[j+1] = marks[j+1],marks[j]

print(marks)
