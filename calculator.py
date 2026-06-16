while True:
    print("\n===== Calculator Menu =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    if choice == 7:
        print("Thank you for using Calculator!")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == 1:
        print("Result =", num1 + num2)
    elif choice == 2:
        print("Result =", num1 - num2)
    elif choice == 3:
        print("Result =", num1 * num2)
    elif choice == 4:
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Division by zero is not allowed.")
    elif choice == 5:
        print("Result =", num1 % num2)
    elif choice == 6:
        print("Result =", num1 ** num2)
    else:
        print("Invalid Choice!")