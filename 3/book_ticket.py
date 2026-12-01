def book_ticket(name, num_tickets, price_per_ticket=250):
    total_cost = num_tickets * price_per_ticket
    return name, total_cost


customer, amount = book_ticket(num_tickets=3, name="Arun")
print(customer, "has to pay:", amount)

customer, amount = book_ticket(price_per_ticket=300, num_tickets=2, name="Priya")
print(customer, "has to pay:", amount)
