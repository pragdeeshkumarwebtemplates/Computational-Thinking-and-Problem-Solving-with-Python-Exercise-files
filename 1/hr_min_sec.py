seconds = int(input("Enter the seconds in number: "))

h = seconds // 3600
hr = seconds % 3600

m = hr // 60
s = hr % 60

print(h, " : ", m, " : ", s) 
