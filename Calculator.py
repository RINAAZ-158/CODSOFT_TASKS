while True:
    print("\n--- Simple Calculator ---")
    num1 = float(input("Enter first number: "))
    op = input("Choose operation (+, -, *, /) or 'q' to quit: ")

    if op == 'q':
        break

    num2 = float(input("Enter second number: "))

    if op == '+':
        print(f"Result: {num1 + num2}")
    elif op == '-':
        print(f"Result: {num1 - num2}")
    elif op == '*':
        print(f"Result: {num1 * num2}")
    elif op == '/':
        print(f"Result: {num1 / num2}" if num2 != 0 else "Error: Cannot divide by zero!")
    else:
        print("Invalid operator!")
