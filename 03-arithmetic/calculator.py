# Read two numbers
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

# Print the sum, difference, product and quotient
print("Sum = ", a+b)
print("Diff = ", a-b)
print("Pro = ", a*b)
if b != 0:
    print("Quotient:", a / b)
else:
    print("Cannot divide by zero")