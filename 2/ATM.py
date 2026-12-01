print("\n\nWelcome to the ATM\n\n")
pin = int(input("Create a 4-digit PIN to access your account: "))
balance = int(input("Enter the minimum balance amount you are going to deposit: "))
print("\nSuccessfully created account")

isON = True

while isON:
    # Moved inside the loop so the user can re-try if they type it wrong
    pins = int(input("\nEnter your account PIN to access the menu (or 0 to cancel): "))
    
    if pins == 0:
        print("Transaction cancelled.")
        break

    if pins == pin:
        print("\n--- ATM MENU ---")
        print("Check balance (1)")
        print("Deposit money (2)")
        print("Withdraw money (3)")
        print("Change PIN (4)")
        print("Exit (5)")
        choice = int(input("Enter your choice (1-5): "))

        match choice:
            case 1:
                print("Current Balance: ₹", balance)
            case 2:
                dep = int(input("Enter the amount of money to be deposited: "))
                balance += dep
                print(f"Successfully deposited. New Balance: ₹{balance}")
            case 3:
                wth = int(input("Enter the amount of money to be withdrawn: "))
                # Added protection against overdrawing account
                if wth > balance:
                    print("Insufficient funds! Transaction denied.")
                else:
                    balance -= wth  # Fixed variable from 'dep' to 'wth'
                    print(f"Please collect cash. Remaining Balance: ₹{balance}")
            case 4:
                cpin = int(input("Enter your new 4-digit PIN: "))
                pin = cpin
                print("PIN successfully updated!")
            case 5:
                print("Thank you for using our ATM. Goodbye!")
                isON = False  # Properly terminates the while loop
    else:
        print("Incorrect PIN. Please try again.")
