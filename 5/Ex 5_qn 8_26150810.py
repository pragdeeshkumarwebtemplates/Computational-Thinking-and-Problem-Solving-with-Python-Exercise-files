product = ("Wireless Mouse", "Electronics", 799, 4.5)

print("Original Product Tuple:", product)
print("-" * 50)

print("a) Product Name and Price (using indexing):")
print("   Product Name:", product[0])
print("   Price:", product[2])
print()

print("b) Category and Rating (using slicing):")
print("   Category:", product[1:2])
print("   Rating:", product[3:4])
print()

print("c) Check value presence:")
user_input = input("   Enter a value to check in the tuple: ")

check_value = user_input
if user_input.isdigit():
    check_value = int(user_input)
else:
    try:
        check_value = float(user_input)
    except ValueError:
        pass

if check_value in product or user_input in product:
    print(f"   Result: '{user_input}' IS present in the tuple.")
else:
    print(f"   Result: '{user_input}' is NOT present in the tuple.")
print()

print("d) Number of elements in the tuple:")
print("   Total elements:", len(product))
print()

print("e) Unpacking and meaningful sentence:")
name, category, price, rating = product
print(f"   The item '{name}' is categorized under '{category}', priced at ₹{price}, and holds a customer rating of {rating} stars.")
print()

print("f) Concatenation with a new tuple:")
extra_details = (15, True)
new_product = product + extra_details
print("   Extra details tuple:", extra_details)
print("   New concatenated tuple:", new_product)
