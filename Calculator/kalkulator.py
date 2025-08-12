def maths(first_number, second_number, operation):
    if operation == "+":
        return first_number + second_number
    elif operation == "-":
        return first_number - second_number
    elif operation == "*":
        return first_number * second_number
    elif operation == "/":
        return first_number / second_number
    else:
        return None  # invalid operation

still_calculating = True

num1 = int(input("What's the first number? "))

while still_calculating:
    operation = input("Choose an operation (+, -, *, /): ")
    num2 = int(input("What's the next number? "))

    output = maths(num1, num2, operation)

    if output is None:
        print("Invalid operation.")
        continue

    print(f"Result: {output}")

    cont = input(f"Type 'y' to continue calculating with {output}, or 'n' to start a new calculation: ")
    if cont.lower() == "y":
        num1 = output
    elif cont.lower() == "n":
        num1 = int(input("What's the first number? "))
    else:
        print("Invalid choice. Stopping calculator.")
        still_calculating = False