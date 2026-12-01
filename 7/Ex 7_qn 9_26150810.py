f1 = open("secret.txt", "r")
f2 = open("decode.txt", "w")
r = f1.read()
rev_s = r[::-1]
f2.write(rev_s)
f1.close()
f2.close()
