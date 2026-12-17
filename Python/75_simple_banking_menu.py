balance=10000.0
while True:
    print("\n1. Deposit\n2. Withdraw\n3. Check Balance\n4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==4:
        print("Exiting...")
        break
    if choice==1:
        amount=float(input("Deposit amount: "))
        if amount>0:
            balance+=amount
            print("updated balance:", balance)
    elif choice==2:
        amount=float(input("Withdraw amount: "))
        if amount>0 and amount<=balance:
            balance-=amount
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance.")
             
    elif choice==3:
        print("Total Balance:", balance)  
    else:
        print("Invalid choice. Please try again.")               


        