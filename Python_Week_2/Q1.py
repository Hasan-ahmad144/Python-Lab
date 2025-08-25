def extract_digits_reverse(number):

    if number == 0:
        return 0


    digits = []


    while number > 0:


        last_digit = number % 10


        digits.append(last_digit)

        # Integer division (//) removes the last digit from the number.
        # For example, 123 // 10 = 12.
        number = number // 10

    # Return the list of digits, which are now in reverse order
    # of their appearance in the original number.
    return digits

# --- Example Usage ---

# Test with a positive integer
num1 = 12345
reversed_digits1 = extract_digits_reverse(num1)
print(f"Original number: {num1}")
print(f"Digits in reverse order: {reversed_digits1}") # Expected: [5, 4, 3, 2, 1]
#print("-" * 30)

# Test with another positive integer
num2 = 908
reversed_digits2 = extract_digits_reverse(num2)
print(f"Original number: {num2}")
print(f"Digits in reverse order: {reversed_digits2}") # Expected: [8, 0, 9]


# Test with a single-digit number
,,,
# Test with a negative integer (optional: handle by taking absolute value)
# For this program, we'll process the absolute value.
'''num5 = -678
reversed_digits5 = extract_digits_reverse(abs(num5)) # Using abs() to handle negative numbers
print(f"Original number: {num5}")
print(f"Digits in reverse order (from absolute value): {reversed_digits5}") # Expected: [8, 7, 6]

'''