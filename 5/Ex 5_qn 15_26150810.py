text = "Python is an incredible and versatile programming language"

l = [i.upper() for i in text.split() if len(i)>3]

print(l)
