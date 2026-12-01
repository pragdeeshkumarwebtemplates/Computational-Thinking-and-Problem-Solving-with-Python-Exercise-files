songs = ["Shape of You", "Believer", "Perfect", "Memories"] 
duration = [4.2, 3.4, 4.4, 3.1]

d=dict(zip(songs, duration))

print(d)
for k,v in d.items():
    print(f"Songs: {k}, Duration: {v}")
print(max(d.keys()))
sumw=0
for i in d.values():
    if i < 4:
        print(i)
    sumw+=i
print(sumw)
