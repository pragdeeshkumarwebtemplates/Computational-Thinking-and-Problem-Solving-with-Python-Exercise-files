products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000, "Webcam": 2500}

asc_name = dict(sorted(products.items()))
print(asc_name)

desc_name = dict(sorted(products.items(), reverse=True))
print(desc_name)

asc_price = dict(sorted(products.items(), key=lambda x: x[1]))
print(asc_price)

desc_price = dict(sorted(products.items(), key=lambda x: x[1], reverse=True))
print(desc_price)

mx = max(products, key=products.get)
mn = min(products, key=products.get)
print(mx, products[mx])
print(mn, products[mn])
