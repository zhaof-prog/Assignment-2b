#Assignment 5b
#Author: Fang Zhao
#GitHub username: zhaof
#Description: Write a function that takes as a parameter a list of numbers

# Step 1: def find_median

def find_median(num_list):
    """Returns the statistical median of the numbers in num_list."""

    # Step 2: sort the list so order does not affect the result
    sorted_list = sorted(num_list)

    # Step 3: find the median
    length = len(sorted_list)
    middle = length // 2

    # If there's an odd number of items
    if length % 2 == 1:
        return sorted_list[middle]
    # If there's an even number of items
    else:
        return (sorted_list[middle - 1] + sorted_list[middle]) / 2

# Step 4: test
#some_nums = [13, 7, -3, 82, 4]
#result = find_median(some_nums)
#print(result)