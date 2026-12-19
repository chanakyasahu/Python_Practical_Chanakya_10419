# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = 0
    for digit in digits:
        total += int(digit) ** power
    return total == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime check and prime factors")
    print("2. Armstrong and palindrome")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if choice == 1:
        try:
            n = int(input("Enter a positive number: "))
            if n <= 0:
                print("Number must be positive.")
                continue
            print("Prime number:", prime_check(n))
            print("Prime factors:", prime_factors(n))
        except ValueError:
            print("Invalid number.")
            continue

    elif choice == 2:
        try:
            n = int(input("Enter a non-negative number: "))
            if n < 0:
                print("Please enter a non-negative number.")
                continue
            print("Armstrong number:", is_armstrong(n))
            print("Palindrome number:", is_palindrome(n))
        except ValueError:
            print("Invalid number.")
            continue

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            g = gcd(a, b)
            l = 0 if g == 0 else abs(a * b) // g
            print("GCD:", g)
            print("LCM:", l)
        except ValueError:
            print("Invalid input.")
            continue

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("Rows must be positive.")
                continue
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        except ValueError:
            print("Invalid number of rows.")
            continue

    elif choice == 5:
        print("Program ended.")
        break

    elif choice == 6:
        pass  # Placeholder for a future option

    else:
        print("Invalid choice. Try again.")
        continue