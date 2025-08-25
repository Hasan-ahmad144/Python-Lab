def count_digits_while_loop(number):
    """
    Counts the total number of digits in an integer using a while loop.

    Args:
        number (int): The integer for which to count the digits.

    Returns:
        int: The total count of digits in the number.
    """
    # Handle the special case for 0, which has one digit.
    if number == 0:
        return 1

    # Take the absolute value to handle negative numbers correctly.
    # For example, -123 has 3 digits, just like 123.
    number = abs(number)

    # Initialize a counter for the digits.
    count = 0

    # Use a while loop to repeatedly divide the number by 10
    # until it becomes 0. Each division effectively "removes" one digit.
    while number > 0:
        # Increment the counter for each digit found.
        count += 1
        # Perform integer division to remove the last digit.
        number = number // 10

    # Return the final count of digits.
    return count

# --- Example Usage ---

# Test with various positive integers
num1 = 12345
print(f"The number {num1} has {count_digits_while_loop(num1)} digits.") # Expected: 5
print("-" * 30)

num2 = 9
print(f"The number {num2} has {count_digits_while_loop(num2)} digits.") # Expected: 1
print("-" * 30)

num3 = 1000
print(f"The number {num3} has {count_digits_while_loop(num3)} digits.") # Expected: 4
print("-" * 30)

# Test with zero
num4 = 0
print(f"The number {num4} has {count_digits_while_loop(num4)} digits.") # Expected: 1
print("-" * 30)

# Test with a negative integer
num5 = -56789
print(f"The number {num5} has {count_digits_while_loop(num5)} digits.") # Expected: 5
print("-" * 30)

num6 = -1
print(f"The number {num6} has {count_digits_while_loop(num6)} digits.") # Expected: 1
print("-" * 30)
