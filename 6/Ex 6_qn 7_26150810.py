products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000, 
"Webcam": 2500}
ap = dict(sorted(products.items()))
dp = dict(sorted(products.items(), reverse=True))
app = dict(sorted(products.items(), key=lambda item: item[1]))
dpp = dict(sorted(products.items(), key=lambda item: item[1], reverse=True))
print(ap)
print(dp)
print(app)
print(dpp)


