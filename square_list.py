# Assignment 8a
# Author: Fang Zhao
# GitHub username: zhaof
# Description: takes as a parameter a list of numbers and
# replaces each value with the square of that value.

# step 1 define square_list function

def square_list(nums):
    """
    Mutate the list nums by replacing each value
    with its square. Does not return anything.
    """
    for i in range(len(nums)):
        nums[i] = nums[i] * nums[i]

# Test
# nums = [7, -3, 12, 9]
# square_list(nums)
# print(nums)  # This should print [49, 9, 144, 81]