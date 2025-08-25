# -*- coding: utf-8 -*-
"""
Created on Wed Jul 30 10:41:54 2025

'@a'uthor: H'P'
"""
'''
number=(input("enter the number"))
reversed_number=number[::-1] 


if number==reversed_number:
     print("the number is pallindrome",number)
else:
     print("the given number is not pallindrom",number)
           
           
       '''    
           
         
''' def is_palindrome(number):
    # Convert number to string
    original = str(number)
    reversed_num = original[::-1]

    # Compare original and reversed string
    return original == reversed_num

# Input from the user
num = int(input("Enter a number: "))

if is_palindrome(num):
    print(f"{num} is a palindrome.")
else:
    print(f"{num} is not a palindrome.")
    '''
    
# Function to check if a number is a palindrome
def is_palindrome(number):
    original_number = number
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number = number // 10

    return original_number == reversed_number

# Get input from user
num = int(input("Enter a number: "))

# Check and display result
if is_palindrome(num):
    print(f"{num} is a palindrome.")
else:
    print(f"{num} is not a palindrome.")
