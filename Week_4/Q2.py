def check_first_last(nums):
    
    
    
    if len(nums) == 0:
        return False 
    return nums[0] == nums[-1]



print(check_first_last([10, 20, 30, 10]))  # True
print(check_first_last([1, 2, 3, 4]))      # False
