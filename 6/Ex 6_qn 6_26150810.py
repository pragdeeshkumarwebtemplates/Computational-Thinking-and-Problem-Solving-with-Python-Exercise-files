review = "good product good quality excellent product good quality".split()

d={}
for word in review:
    if word not in d:
        count = review.count(word)
        d.update({ word: count })
        
print(d)
for k,v in d.items():
    if v > 1:
        print(k)
