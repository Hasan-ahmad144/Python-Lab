# Input from user
num = int(input("Enter a number: "))

# Make sure to handle 0 correctly
if num == 0:
    count = 1
else:
    count = 0
    num = abs(num)  # To handle negative numbers

    while num > 0:
        num = num // 10  # Remove the last digit
        count += 1

print("Total digits:", count)