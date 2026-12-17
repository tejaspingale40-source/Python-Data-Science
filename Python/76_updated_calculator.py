
while True:
    a = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    b = float(input("Enter second number: "))

    if op == "+":
        print("Result:", a + b)

    elif op == "-":
        print("Result:", a - b)

    elif op == "*":
        print("Result:", a * b)

    elif op == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero")

    else:
        print("Invalid operator")

    print("\n1. Continue")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "2":
        print("Calculator closed. Thank you!")
        break

    elif choice == "1":
        continue

    else:
        print("Invalid choice. Please try again.")
        break
