text = input("Enter a string: ")
result = ""

for character in text:
    if character == "a":
        result += "*"
    else:
        result += character

print(result)
