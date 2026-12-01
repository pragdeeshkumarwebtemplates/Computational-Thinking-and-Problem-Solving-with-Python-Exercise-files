email = input("Enter your email address: ").strip().lower()
allowed_domains = ("@snuchennai.edu.in", "@snu.edu.in")

if email.endswith(allowed_domains):
    print("Valid email address")
else:
    print("Invalid email address")
