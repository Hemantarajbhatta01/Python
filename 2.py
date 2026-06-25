balance = 0

while True:
    print("\n--- ATM Menu ---")
    print("1. Check Balance")
    print("2. Deposit Funds")
    print("3. Withdraw Funds")
    print("4. Exit")

    choice = input("Enter choice (1-4): ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Deposited:", amount)

    elif choice == "3":
        amount = int(input("Enter withdraw amount: "))
        if amount > balance:
            print("Insufficient funds! Withdrawal denied.")
        else:
            balance -= amount
            print("Withdrawn:", amount)

    elif choice == "4":
        print("Exiting ATM. Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
