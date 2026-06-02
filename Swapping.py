def swap_numbers(a, b, choice):

    if choice == 1:
        # Using Temporary Variable
        temp = a
        a = b
        b = temp
        print("Swapping using Temporary Variable")

    elif choice == 2:
        # Using Arithmetic Operators
        a = a + b
        b = a - b
        a = a - b
        print("Swapping using Arithmetic Operators")

    elif choice == 3:
        # Using Multiplication and Division
        a = a * b
        b = a / b
        a = a / b
        print("Swapping using Multiplication and Division")

    elif choice == 4:
        # Using Tuple Unpacking
        a, b = b, a
        print("Swapping using Tuple Unpacking")

    else:
        print("Invalid Choice")
        return

    print("After Swapping:")
    print("a =", a)
    print("b =", b)


# Main Program
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("\nChoose Swapping Method:")
print("1. Temporary Variable")
print("2. Arithmetic Operators")
print("3. Multiplication and Division")
print("4. Tuple Unpacking")

choice = int(input("Enter your choice (1-4): "))

swap_numbers(a, b, choice)