password = input("Enter a password: ")
missing = []

if len(password) < 8:
    missing.append("At least 8 characters")
if not any(character.isupper() for character in password):
    missing.append("At least one uppercase letter")
if not any(character.islower() for character in password):
    missing.append("At least one lowercase letter")
if not any(character.isdigit() for character in password):
    missing.append("At least one digit")
if not any(not character.isalnum() for character in password):
    missing.append("At least one special character")

if not missing:
    print("Strong password")
else:
    print("Weak password. Missing requirements:")
    for requirement in missing:
        print(requirement)
