import math


# FUNCTIONS

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):

    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"


def percentage(a, b):
    return (a / b) * 100


def power(a, b):
    return a ** b


def square_root(num):

    if num >= 0:
        return math.sqrt(num)
    else:
        return "Invalid Number"


# MAIN PROGRAM

while True:

    print("\n===== CALCULATOR =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Percentage")
    print("6. Power")
    print("7. Square Root")
    print("8. Exit")

    choice = input("Enter choice: ")

    # EXIT
    if choice == "8":
        print("Calculator Closed")
        break

    # SQUARE ROOT
    elif choice == "7":

        num = float(input("Enter number: "))

        print("Answer =", square_root(num))

    # OTHER OPERATIONS
    else:

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Answer =", add(a, b))

        elif choice == "2":
            print("Answer =", subtract(a, b))

        elif choice == "3":
            print("Answer =", multiply(a, b))

        elif choice == "4":
            print("Answer =", divide(a, b))

        elif choice == "5":
            print("Percentage =", percentage(a, b), "%")

        elif choice == "6":
            print("Answer =", power(a, b))

        else:
            print("Invalid Choice")