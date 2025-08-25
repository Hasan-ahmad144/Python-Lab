def sum_digits(number):
    """
    Calculates the sum of the digits of a given integer.

    Args:
        number (int): The integer whose digits are to be summed.

    Returns:
        int: The sum of the digits.
    """
    # Take the absolute value to handle negative numbers correctly.
    # The sum of digits for -123 is the same as for 123 (1+2+3=6).
    number = abs(number)

    # Initialize a variable to store the sum of digits.
    digit_sum = 0

    # Handle the special case where the input number is 0.
    # The sum of digits for 0 is 0.
    if number == 0:
        return 0

    # Use a while loop to extract and sum each digit.
    # The loop continues as long as the number is greater than 0.
    while number > 0:
        # Get the last digit using the modulo operator (%).
        # For example, 123 % 10 will give 3.
        last_digit = number % 10

        # Add the extracted digit to the running sum.
        digit_sum += last_digit

        # Remove the last digit from the number using integer division (//).
        # For example, 123 // 10 will give 12.
        number = number // 10

    # Return the total sum of the digits.
    return digit_sum

# --- Example Usage ---

# Test with a positive integer
num1 = 12345
result1 = sum_digits(num1)
print(f"The sum of digits of {num1} is: {result1}") # Expected: 1 + 2 + 3 + 4 + 5 = 15
print("-" * 30)

# Test with a single-digit number
num2 = 7
result2 = sum_digits(num2)
print(f"The sum of digits of {num2} is: {result2}") # Expected: 7
print("-" * 30)

# Test with a number containing zeros
num3 = 9080
result3 = sum_digits(num3)
print(f"The sum of digits of {num3} is: {result3}") # Expected: 9 + 0 + 8 + 0 = 17
print("-" * 30)

# Test with zero
num4 = 0
result4 = sum_digits(num4)
print(f"The sum of digits of {num4} is: {result4}") # Expected: 0
print("-" * 30)

# Test with a negative integer
num5 = -567
result5 = sum_digits(num5)
print(f"The sum of digits of {num5} is: {result5}") # Expected: 5 + 6 + 7 = 18
print("-" * 30)

# Test with a larger number
num6 = 987654321
result6 = sum_digits(num6)
print(f"The sum of digits of {num6} is: {result6}") # Expected: 45
print("-" * 30)
