# Assignment 8a
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Write a function named reverse_list
# that takes as a parameter a list and
# reverses the order of the elements in that list.
# It should not return anything - it should mutate the original list.
# This can be done trivially using slices,
# but your function must not use any slicing
# (you may use indexing, but not slicing).

# Step 1: define reverse_list
def reverse_list(vals):
    """
       Reverse the list vals in place.
       Does not return anything.
       Must not use slicing.
    """
    # Step 2: Make an empty list to hold reversed values
    reversed_vals = []

    # Step 3: Add the values from vals into reversed_vals in reverse order
    for i in range(len(vals)-1, -1, -1):
        reversed_vals.append(vals[i])

    # Step 4: Copy the reversed values back into the original list
    for i in range(len(vals)):
        vals[i] = reversed_vals[i]

# Step 5: Test
# vals = [7, -3, 12, 9]
# reverse_list(vals)
# print(vals)  # This should print [9, 12, -3, 7]