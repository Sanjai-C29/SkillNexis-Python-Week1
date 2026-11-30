from datetime import datetime

# Account details
ACCOUNT_HOLDER = "Sanjai"
ACCOUNT_NUMBER = "1234567890"
CORRECT_PIN = "1234"

balance = 5000.00
transactions = []


# Display account information
def display_account():
    print("\n========== ACCOUNT DETAILS ==========")
    print("Account Holder :", ACCOUNT_HOLDER)
    print("Account Number :", ACCOUNT_NUMBER)
    print("=====================================")


# Check account balance
def check_balance():
    print("\nAvailable Balance: Rs.", format(balance, ".2f"))


# Deposit money
def deposit_money():
    global balance

    try:
        amount = float(input("\nEnter deposit amount: Rs. "))

        if amount <= 0:
            print("Please enter a valid amount.")
            return

        balance += amount
        transactions.append(
            (datetime.now().strftime("%d-%m-%Y %H:%M"),
             "Deposit", amount)
        )

        print("Deposit successful!")
        print("Updated Balance: Rs.", format(balance, ".2f"))

    except ValueError:
        print("Invalid input! Enter a numeric amount.")


# Withdraw money
def withdraw_money():
    global balance

    try:
        amount = float(input("\nEnter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Please enter a valid amount.")

        elif amount > balance:
            print("Insufficient account balance.")

        else:
            balance -= amount
            transactions.append(
                (datetime.now().strftime("%d-%m-%Y %H:%M"),
                 "Withdrawal", amount)
            )

            print("Please collect your cash.")
            print("Remaining Balance: Rs.", format(balance, ".2f"))

    except ValueError:
        print("Invalid input! Enter a numeric amount.")


# Display transaction history
def transaction_history():
    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions available.")

    else:
        for date, transaction_type, amount in transactions:
            print(date, "|", transaction_type,
                  "| Rs.", format(amount, ".2f"))

    print("=========================================")


# Display mini statement
def mini_statement():
    print("\n============= MINI STATEMENT =============")
    print("Account Holder:", ACCOUNT_HOLDER)
    print("Account Number:", ACCOUNT_NUMBER)
    print("Current Balance: Rs.", format(balance, ".2f"))

    print("\nRecent Transactions:")

    if not transactions:
        print("No recent transactions.")

    else:
        for date, transaction_type, amount in transactions[-5:]:
            print(transaction_type, "- Rs.",
                  format(amount, ".2f"), "|", date)

    print("==========================================")


# ATM login system
def atm_login():
    attempts = 3

    while attempts > 0:
        pin = input("\nEnter your 4-digit ATM PIN: ")

        if pin == CORRECT_PIN:
            print("\nLogin Successful!")
            display_account()
            return True

        attempts -= 1
        print("Incorrect PIN!")

        if attempts > 0:
            print("Attempts remaining:", attempts)

    print("\nYour account session has been locked.")
    return False


# Main ATM menu
def atm_system():

    print("===================================")
    print("       WELCOME TO PYTHON ATM       ")
    print("===================================")

    if not atm_login():
        return

    while True:

        print("\n========== ATM MAIN MENU ==========")
        print("1. Account Details")
        print("2. Check Balance")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Transaction History")
        print("6. Mini Statement")
        print("7. Logout")
        print("===================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            display_account()

        elif choice == "2":
            check_balance()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            withdraw_money()

        elif choice == "5":
            transaction_history()

        elif choice == "6":
            mini_statement()

        elif choice == "7":
            print("\nThank you for using Python ATM!")
            print("You have successfully logged out.")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")


# Execute ATM application
atm_system()