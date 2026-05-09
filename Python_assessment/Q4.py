"""Write a menu-driven banking application using a while loop that allows 
users to deposit, withdraw, check balance, and exit only when the user chooses the exit option."""

# Menu-Driven Banking Application

# Initial balance
balance = 0

# Infinite loop until user exits
while True:
    print("\n===== Banking Menu =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    # User choice
    choice = int(input("Enter your choice (1-4): "))

    # Deposit
    if choice == 1:
        amount = float(input("Enter amount to deposit: "))
        
        if amount > 0:
            balance += amount
            print("Amount deposited successfully.")
        else:
            print("Invalid deposit amount.")

    # Withdraw
    elif choice == 2:
        amount = float(input("Enter amount to withdraw: "))
        
        if amount <= balance:
            balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    # Check balance
    elif choice == 3:
        print("Current Balance: ₹", balance)

    # Exit
    elif choice == 4:
        print("Thank you for using the banking application.")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please select between 1 and 4.")
        
        #output:
        #===== Banking Menu =====
        #1. Deposit
        #2. Withdraw
        #3. Check Balance
        #4. Exit
        #Enter your choice (1-4): 1
        #Enter amount to deposit: 500
        #Amount deposited successfully.
        #        #===== Banking Menu =====
        #1. Deposit
        #2. Withdraw
        #3. Check Balance
        #4. Exit
        #Enter your choice (1-4): 3
        #Current Balance: ₹ 500.0
        #        #===== Banking Menu =====
        #1. Deposit
        #2. Withdraw
        #3. Check Balance
        #4. Exit
        #Enter your choice (1-4): 2
        #Enter amount to withdraw: 200
        #Withdrawal successful.
        #        #===== Banking Menu =====
        #1. Deposit
        #2. Withdraw
        #3. Check Balance
        #4. Exit
        #Enter your choice (1-4): 3
        #Current Balance: ₹ 300.0
        #        #===== Banking Menu =====
        #1. Deposit
        #2. Withdraw
        #3. Check Balance
        #4. Exit        