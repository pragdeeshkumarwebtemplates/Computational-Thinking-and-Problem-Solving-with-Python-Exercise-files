a = input("Enter a text to transform to uppercase: ")

def to_up(text):
    result = ""
    for char in text:
        if 'a' <= char <= 'z':
            uppercase_chars = chr(ord(char) - 32)
            result+=uppercase_chars

        else:
            result+=char
            
    return result

res = to_up(a)

print("Uppercase: ", res)
