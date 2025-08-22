# Python calculator

try:
    while True:
        operator = input("Enter an operator (+ - * /): ")

        # Validate operator
        if operator not in ["+", "-", "*", "/"]:
            print("Invalid operator. Please enter a valid operator (+ - * /).")
            continue

        num1 = float(input("Enter the 1st number: "))
        num2 = float(input("Enter the 2nd number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Division by zero is not allowed.")
                continue
            result = num1 / num2

        print(f"{num1} {operator} {num2} = {result}")
        break  # Exit the loop after a successful calculation

except ValueError:
    print("Invalid input. Please enter numeric values.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
