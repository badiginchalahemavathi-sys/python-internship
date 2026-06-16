balance = 10000
transactions = []

while True:
    print("\n===== ATM Menu =====")
    print("1. Balance Inquiry")
    print("2. Cash Withdrawal")
    print("3. Cash Deposit")
    print("4. Mini Statement")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Available Balance:", balance)

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= balance:
            balance -= amount
            transactions.append(f"Withdrawn: {amount}")
            print("Please collect your cash.")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance!")

    elif choice == 3:
        amount = float(input("Enter deposit amount: "))
        balance += amount
        transactions.append(f"Deposited: {amount}")
        print("Amount Deposited Successfully.")
        print("Updated Balance:", balance)

    elif choice == 4:
        print("\n----- Mini Statement -----")
        if len(transactions) == 0:
            print("No Transactions Yet.")
        else:
            for t in transactions:
                print(t)

    elif choice == 5:
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid Choice!")
        