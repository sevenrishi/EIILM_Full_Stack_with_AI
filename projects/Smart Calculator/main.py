#Author: Saptarshi Mondal

from datetime import datetime
import math

# Global variables
history = []
last_answer = None


# ---------- INPUT FUNCTIONS ----------

def get_number(message):
    while True:
        value = input(message).strip()

        if value.lower() == "ans":
            if last_answer is None:
                print("No previous answer available!")
                continue
            return last_answer

        try:
            return float(value)
        except ValueError:
            print("Invalid input! Enter a valid number or ANS.")


def get_integer(message):
    while True:
        value = input(message).strip()

        try:
            return int(value)
        except ValueError:
            print("Please enter a valid integer.")


# ---------- HISTORY FUNCTION ----------

def save_history(operation, result):
    global last_answer

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    history.append(
        f"{current_time} | {operation} = {result}"
    )

    if isinstance(result, (int, float)):
        last_answer = result


def show_result(operation, result):
    print("\nResult:", result)
    save_history(operation, result)


# ---------- BASIC OPERATIONS ----------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


def modulus(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a % b


def power(a, b):
    return a ** b


def floor_division(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a // b


# ---------- ADVANCED OPERATIONS ----------

def square(a):
    return a ** 2


def cube(a):
    return a ** 3


def square_root(a):
    if a < 0:
        return "Cannot calculate real square root of negative number!"
    return math.sqrt(a)


def factorial(a):
    if a < 0 or not a.is_integer():
        return "Factorial requires a non-negative integer!"
    return math.factorial(int(a))


def percentage(a, b):
    return (a / 100) * b


def absolute(a):
    return abs(a)


# ---------- NUMBER ANALYSIS ----------

def check_prime(n):
    if n < 2 or not n.is_integer():
        return "Not a prime number"

    n = int(n)

    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return "Not a prime number"

    return "Prime number"


def check_even_odd(n):
    if not n.is_integer():
        return "Please enter a whole number"

    if int(n) % 2 == 0:
        return "Even Number"
    return "Odd Number"


def maximum_minimum(numbers):
    return max(numbers), min(numbers)


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


# ---------- DISPLAY MENU ----------

def display_menu():

    print("\n" + "=" * 42)
    print("             SMART CALCULATOR")
    print("=" * 42)

    print("\nBASIC OPERATIONS")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Floor Division")

    print("\nADVANCED OPERATIONS")
    print("8. Square")
    print("9. Cube")
    print("10. Square Root")
    print("11. Factorial")
    print("12. Percentage")
    print("13. Absolute Value")

    print("\nNUMBER ANALYSIS")
    print("14. Check Prime Number")
    print("15. Check Even or Odd")
    print("16. Maximum and Minimum")
    print("17. Calculate Average")

    print("\nCALCULATOR UTILITIES")
    print("18. View History")
    print("19. Clear History")
    print("20. Show Last Answer (ANS)")

    print("\n0. Exit")
    print("=" * 42)


# ---------- MAIN PROGRAM ----------

while True:

    display_menu()

    choice = get_integer("Enter your choice: ")

    if choice == 0:
        print("Thank you for using Smart Calculator Pro!")
        break

    elif choice in range(1, 8):

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        operations = {
            1: ("Addition", add),
            2: ("Subtraction", subtract),
            3: ("Multiplication", multiply),
            4: ("Division", divide),
            5: ("Modulus", modulus),
            6: ("Power", power),
            7: ("Floor Division", floor_division)
        }

        name, function = operations[choice]
        result = function(a, b)

        show_result(f"{name} ({a}, {b})", result)

    elif choice in range(8, 14):

        a = get_number("Enter a number: ")

        operations = {
            8: ("Square", square),
            9: ("Cube", cube),
            10: ("Square Root", square_root),
            11: ("Factorial", factorial),
            13: ("Absolute Value", absolute)
        }

        if choice == 12:
            percentage_value = get_number("Enter percentage: ")
            total = get_number("Enter total value: ")

            result = percentage(percentage_value, total)

            show_result(
                f"{percentage_value}% of {total}", result
            )

        else:
            name, function = operations[choice]
            result = function(a)

            show_result(f"{name} ({a})", result)

    elif choice == 14 or choice == 15:

        a = get_number("Enter a number: ")

        if choice == 14:
            result = check_prime(a)
            show_result(f"Prime Check ({a})", result)
        else:
            result = check_even_odd(a)
            show_result(f"Even/Odd Check ({a})", result)

    elif choice == 16 or choice == 17:

        count = get_integer("How many numbers? ")

        if count <= 0:
            print("Please enter a positive count.")
            continue

        numbers = []

        for i in range(count):
            num = get_number(f"Enter number {i + 1}: ")
            numbers.append(num)

        if choice == 16:
            maximum, minimum = maximum_minimum(numbers)

            result = f"Maximum: {maximum}, Minimum: {minimum}"

            print(result)
            save_history("Maximum and Minimum", result)

        else:
            result = calculate_average(numbers)
            show_result("Average", result)

    elif choice == 18:

        print("\n----- CALCULATION HISTORY -----")

        if len(history) == 0:
            print("No calculation history available.")
        else:
            for item in history:
                print(item)

    elif choice == 19:

        history.clear()
        print("Calculation history cleared!")

    elif choice == 20:

        if last_answer is None:
            print("No previous numerical answer available.")
        else:
            print("Last Answer:", last_answer)

    else:
        print("Invalid choice! Please select a valid option.")
