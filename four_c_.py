def fibonacci_nth(n):
    # Base cases (assuming 1-based indexing: 0, 1, 1, 2, 3...)
    if n == 1:
        return 0
    elif n == 2:
        return 1
    # Recursive case
    return fibonacci_nth(n - 1) + fibonacci_nth(n - 2)


n = int(input("Enter the term position N (N >= 1): "))

if n <= 0:
    print("Please enter a positive integer greater than 0.")
else:
    print(f"Term {n} of the Fibonacci series is: {fibonacci_nth(n)}")