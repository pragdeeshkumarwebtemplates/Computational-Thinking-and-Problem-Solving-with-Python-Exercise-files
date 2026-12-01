def calculate_subtotal(*prices):
    return sum(prices)


def calculate_discount(amount, discount=5):
    return amount * (discount / 100)


def calculate_tax(amount, tax_rate=18):
    return amount * (tax_rate / 100)


def generate_bill(*prices, discount=5, tax_rate=18):
    subtotal = calculate_subtotal(*prices)
    discount_amount = calculate_discount(subtotal, discount)
    taxable_amount = subtotal - discount_amount
    tax_amount = calculate_tax(taxable_amount, tax_rate)
    final_amount = taxable_amount + tax_amount
    return discount_amount, tax_amount, final_amount


print(generate_bill(500, 1500))
