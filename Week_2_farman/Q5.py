# Input from user
num = int(input("Enter an integer: "))

# Make sure we handle negative numbers
num = abs(num)

digit_sum = 0

while num > 0:
    digit = num % 10         # Get last digit
    digit_sum += digit       # Add to sum
    num = num // 10          # Remove last digit

print("Sum of digits is:", digit_sum)