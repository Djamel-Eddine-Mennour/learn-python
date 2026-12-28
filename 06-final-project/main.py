# Print the menu
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("0. Exit")
# Read the choice and print it
choice = int(input("Enter your choice: "))

if choice == 1:
    print("Add")
elif choice == 2:
    print("Subtract")
elif choice == 3:
    print("Multiply")
elif choice == 4:
    print("Divide")
elif choice == 0:
    print("Exit")