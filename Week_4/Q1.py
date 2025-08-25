'''ef cal_sum_sub(a, b):
    """
    This function takes two inputs, a and b,
    and returns both their sum and difference.
    """
    addition = a + b
    subtraction = a - b
    return addition, subtraction  # returns a tuple (addition, subtraction)



num1 = 10
num2 = 5

# Call the function and unpack the returned tuple
sum_result, sub_result = cal_sum_sub(num1, num2)

print("Addition:", sum_result)
print("Subtraction:", sub_result)


#2
'''

def check_first_last(nums):
    


    if len(nums) == 0:
        return False  
    
    return nums[0] == nums[-1]


# Example usage:
print(check_first_last([10, 20, 30, 10]))  # True
print(check_first_last([1, 2, 3, 4]))      # False
print(check_first_last([]))               # False
