def is_prime(num):
    """
    Checks if a given number is a prime number.

    A prime number is a natural number greater than 1 that has no positive
    divisors other than 1 and itself.

    Args:
        num (int): The number to check for primality.

    Returns:
        bool: True if the number is prime, False otherwise.
    """
    # Prime numbers are greater than 1.
    if num <= 1:
        return False
    # 2 is the only even prime number.
    if num == 2:
        return True
    # If the number is even and greater than 2, it's not prime.
    if num % 2 == 0:
        return False

    # Check for divisibility from 3 up to the square root of num,
    # incrementing by 2 (only odd numbers need to be checked).
    # We only need to check up to the square root because if a number `n`
    # has a divisor `d` greater than its square root, then it must also
    # have a divisor `n/d` which is less than its square root.
    i = 3
    while i * i <= num:
        if num % i == 0:
            return False  # Found a divisor, so it's not prime
        i += 2
    return True  # No divisors found, so it's prime

def display_primes_in_range(start, end):
    """
    Displays all prime numbers within a specified range (inclusive).

    Args:
        start (int): The starting number of the range.
        end (int): The ending number of the range.
    """
    print(f"Prime numbers between {start} and {end} are:")
    found_primes = []
    # Iterate through each number in the given range.
    # The range function's second argument is exclusive, so we use end + 1.
    for number in range(start, end + 1):
        if is_prime(number):
            found_primes.append(number)

    if found_primes:
        print(found_primes)
    else:
        print("No prime numbers found in this range.")

# --- Example Usage ---

# Example 1: Find primes between 10 and 50
display_primes_in_range(10, 50)
print("-" * 40)

# Example 2: Find primes between 1 and 10
display_primes_in_range(1, 10)
print("-" * 40)

# Example 3: Find primes in a range with no primes
display_primes_in_range(90, 96)
print("-" * 40)

# Example 4: Find primes including negative numbers (will be handled by is_prime)
display_primes_in_range(-5, 15)
print("-" * 40)

# Example 5: Find primes with a large range
display_primes_in_range(100, 120)
print("-" * 40)
