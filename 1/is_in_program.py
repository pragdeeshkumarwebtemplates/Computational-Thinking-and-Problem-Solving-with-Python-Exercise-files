user_message = " I want to check the refund status of my order "
has_refund = "refund" in user_message

if(has_refund):
    print("Yes, user is asking for refund")
else:
    print("No, user is not asking for refund")

dept1 = "Refunds"
dept2 = dept1

same_memory = dept1 in dept2

if(same_memory):
    print("Same Dept")
else:
    print("Diff. Dept")
