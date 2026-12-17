
balance = 10000.0

def deposit():
    global balance
    amount = float(input("Deposit amount: "))

    if amount > 0:
        balance += amount
        print("Updated balance:", balance)
    else:
        print("Enter a valid amount.")


def withdraw():
    global balance
    amount = float(input("Withdraw amount: "))

    if amount > 0 and amount <= balance:
        balance -= amount
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance.")


def check_balance():
    print("Total Balance:", balance)


def main():
    while True:
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            check_balance()

        elif choice == 4:
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


main()
