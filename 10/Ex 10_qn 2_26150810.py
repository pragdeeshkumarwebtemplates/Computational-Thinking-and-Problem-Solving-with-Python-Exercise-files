import sys

if len(sys.argv) != 5:
    print("Usage: python program.py <customer_name> <product_name> <unit_price> <quantity>")
else:
    customer_name = sys.argv[1]
    product_name = sys.argv[2]
    unit_price = float(sys.argv[3])
    quantity = int(sys.argv[4])

    purchase_amount = unit_price * quantity

    if purchase_amount >= 10000:
        discount_rate = 15
    elif purchase_amount >= 5000:
        discount_rate = 10
    elif purchase_amount >= 2000:
        discount_rate = 5
    else:
        discount_rate = 0

    discount_amount = purchase_amount * discount_rate / 100
    final_amount = purchase_amount - discount_amount

    print("Shopping Bill")
    print("Customer Name:", customer_name)
    print("Product Name:", product_name)
    print("Unit Price:", unit_price)
    print("Quantity:", quantity)
    print("Purchase Amount:", purchase_amount)
    print("Discount Amount:", discount_amount)
    print("Final Bill Amount:", final_amount)
