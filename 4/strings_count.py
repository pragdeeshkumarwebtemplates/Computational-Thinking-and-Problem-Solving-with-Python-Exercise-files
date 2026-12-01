text = input("Enter a string: ")
uppercase = 0
lowercase = 0
digits = 0
special = 0

for character in text:
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1
    elif character.isdigit():
        digits += 1
    else:
        special += 1

print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special characters:", special)
