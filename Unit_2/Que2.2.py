# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def list_sum(values):
    if len(values) == 0:
        return 0
    return values[0] + list_sum(values[1:])

def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return "Hello " + name

def add(a, b):
    global operations
    operations += 1
    return a + b

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Binary search  5. Function arguments and scope")
    print("6. Lambda, filter and map  7. Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number.")
        continue

    if choice == 1:
        n = int(input("How many terms? "))
        if n < 0:
            print("Enter a non-negative number.")
            continue
        print([fibonacci(i) for i in range(n)])

    elif choice == 2:
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue
        print("Factorial:", factorial(n))

    elif choice == 3:
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Sum:", list_sum(values))

    elif choice == 4:
        values = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
        target = int(input("Enter value to search: "))
        print("Sorted list:", values)
        print("Index:", binary_search(values, target, 0, len(values) - 1))

    elif choice == 5:
        print(greet())
        print(greet(name="Abhay"))  # Keyword argument
        print("Addition:", add(10, 20))
        print("Total operations:", operations)

    elif choice == 6:
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        positive = list(filter(lambda x: x >= 0, values))
        even = list(filter(lambda x: x % 2 == 0, positive))
        squared = list(map(lambda x: x ** 2, even))
        discounted = list(map(lambda x: x * 0.9, even))
        print("Non-negative:", positive)
        print("Even numbers:", even)
        print("Squared values:", squared)
        print("10% discounted values:", discounted)

    elif choice == 7:
        break
    else:
        print("Invalid choice.")