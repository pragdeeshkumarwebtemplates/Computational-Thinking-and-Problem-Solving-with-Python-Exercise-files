def assignment_operator(file):
    f = open(file, "r")
    r = f.read()
    tot_cc = len(r)
    tot_wc = len(r.split())
    tot_lc = len(r.splitlines())
    return tot_cc, tot_wc, tot_lc
tot_cc, tot_wc, tot_lc = assignment_operator("ebook.txt")
print(tot_cc, tot_wc, tot_lc)
