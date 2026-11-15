def sum_natural(n):
    # Base case
    if n <= 1:
        return n
    # Recursive case
    return n + sum_natural(n - 1)


num = int(input("Enter a positive integer N: "))

if num < 0:
    print("Please enter a non-negative integer.")
else:
    result = sum_natural(num)
    print(f"The sum of the first {num} natural numbers is: {result}")
