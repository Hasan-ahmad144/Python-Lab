def find_factorial_loop(n):
    """
    Calculates the factorial of a non-negative integer using a loop.

    The factorial of a non-negative integer 'n', denoted by n!, is the
    product of all positive integers less than or equal to 'n'.
    For example, 5! = 5 * 4 * 3 * 2 * 1 = 120.
    The factorial of 0 is defined as 1 (0! = 1).

    Args:
        n (int): The non-negative integer for which to calculate the factorial.

    Returns:
        int: The factorial of the given number.
             Returns an error message if the input is negative.
    """
    # Handle the case of negative input numbers.
    # Factorial is not defined for negative numbers.
    if n < 0:
        return "Factorial is not defined for negative numbers."
    # Handle the base case: factorial of 0 is 1.
    elif n == 0:
        return 1
    # Calculate factorial for positive numbers using a loop.
    else:
        # Initialize the factorial result to 1.
        # This is important because multiplying by 1 doesn't change the value,
        # and it correctly handles the case for n=1 (1! = 1).
        factorial = 1
        # Iterate from 1 up to n (inclusive).
        # The range function goes up to, but not including, the second argument,
        # so we use (n + 1).
        for i in range(1, n + 1):
            # Multiply the current factorial by the current number in the loop.
            factorial *= i  # This is equivalent to factorial = factorial * i
        return factorial

# --- Example Usage ---

# Test with a positive integer
num1 = 5
result1 = find_factorial_loop(num1)
print(f"The factorial of {num1} is: {result1}") # Expected: 120
print("-" * 30)

# Test with 0
num2 = 0
result2 = find_factorial_loop(num2)
print(f"The factorial of {num2} is: {result2}") # Expected: 1
print("-" * 30)

# Test with 1
num3 = 1
result3 = find_factorial_loop(num3)
print(f"The factorial of {num3} is: {result3}") # Expected: 1
print("-" * 30)

# Test with a negative number
num4 = -4
result4 = find_factorial_loop(num4)
print(f"The factorial of {num4} is: {result4}") # Expected: "Factorial is not defined for negative numbers."
print("-" * 30)

# Test with another positive integer
num5 = 7
result5 = find_factorial_loop(num5)
print(f"The factorial of {num5} is: {result5}") # Expected: 5040
print("-" * 30)
