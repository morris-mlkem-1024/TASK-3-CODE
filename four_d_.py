def fibonacci_term(n):
    # Base cases
    if n == 1:
        return 0
    elif n == 2:
        return 1
    # Recursive case
    return fibonacci_term(n - 1) + fibonacci_term(n - 2)

def generate_fibonacci_series(n):
    print(f"First {n} terms of the Fibonacci series:")
    for i in range(1, n + 1):
        print(fibonacci_term(i), end=" ")
    print()


terms = int(input("Enter the number of terms N: "))

if terms <= 0:
    print("Please enter a positive integer greater than 0.")
else:
    generate_fibonacci_series(terms)