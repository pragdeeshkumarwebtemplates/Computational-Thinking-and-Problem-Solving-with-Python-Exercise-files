def display_words():
    f = open("ebook.txt", "r")
    r = f.read()
    lc = []
    rs = r.split()
    for i in rs:
        if len(i) < 4:
            lc.append(i)
    f.close()
    return lc
print(display_words())

