# Initialize choice
choice = -1

while choice != 0:

    # Print the menu
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")

    # Read the choice
    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Add")
        a = float(input("enter the number a: "))
        b = float(input("enter the number b: "))
        print(a, "+", b, "=", a+b)

    elif choice == 2:
        print("Subtract")
        a = float(input("enter the number a: "))
        b = float(input("enter the number b: "))
        print(a, "-", b, "=", a-b)

    elif choice == 3:
        print("Multiply")
        a = float(input("enter the number a: "))
        b = float(input("enter the number b: "))
        print(a, "*", b, "=", a*b)

    elif choice == 4:
        print("Divide")
        a = float(input("enter the number a: "))
        b = float(input("enter the number b: "))

        if b == 0:
            print("Error: Division by zero")
        else:
            print(a, "/", b, "=", a/b)

    elif choice == 0:
        print("End of program. Goodbye!")

    else:
        print("Unknown option")