# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1.Add  2.Subtract  3.Multiply  4.Divide")
    print("5.Power  6.Square root  7.Logarithm  8.Sin")
    print("9.Show history  10.Exit")

    try:
        choice = int(input("Enter choice: "))
        if choice == 10:
            break
        if choice == 9:
            print("History:", history)
            continue

        if choice in (6, 7, 8):
            a = float(input("Enter number: "))
            if choice == 6:
                if a < 0:
                    raise NegativeSqrtError("Square root of a negative number is not allowed.")
                result = math.sqrt(a)
                expression = f"sqrt({a})"
            elif choice == 7:
                result = math.log(a)
                expression = f"log({a})"
            else:
                result = math.sin(math.radians(a))
                expression = f"sin({a} degrees)"
        elif choice in (1, 2, 3, 4, 5):
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == 1:
                result, expression = a + b, f"{a} + {b}"
            elif choice == 2:
                result, expression = a - b, f"{a} - {b}"
            elif choice == 3:
                result, expression = a * b, f"{a} * {b}"
            elif choice == 4:
                result, expression = a / b, f"{a} / {b}"
            else:
                result, expression = a ** b, f"{a} ** {b}"
        else:
            print("Invalid choice.")
            continue

    except ValueError:
        print("Error: Please enter valid numeric input.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Error:", error)
    except (TypeError, Exception) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Calculation attempt completed.")