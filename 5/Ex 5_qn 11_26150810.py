marks = [78, 45, 92, 56, 89, 64]

print("Original Marks:", marks)

n = len(marks)
for i in range(n):
    for j in range(0, n - i - 1):
        if marks[j] > marks[j + 1]:
            marks[j], marks[j + 1] = marks[j + 1], marks[j]

print("Sorted Marks (Ascending Order):", marks)
