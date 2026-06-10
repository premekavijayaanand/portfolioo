while True:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("1. Add")
    print("2. Subtract")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Answer =", a + b)
    else:
        print("Answer =", a - b)

    again = input("Continue? (yes/no): ")

    if again == "no":
        break
