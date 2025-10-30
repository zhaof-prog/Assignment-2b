#Assignment 5b
#Author: Fang Zhao
#GitHub username: zhaof
#Description: Return a new list with duplicates removed, keeping original order.

# Step 1: def without_duplicates

def without_duplicates(my_list):
    """Return a new list with duplicates removed, keeping the first appearance order."""

    # Step 2: Create an empty list
    new_list = []

    # Step 3: Loop through the original list
    for item in my_list:
        if item not in new_list:   # only add it if it's not already in new_list
            new_list.append(item)

    # Step 3: Return the new list which is without duplicates
    return new_list

#Step 4: Test
#my_list = [8, 'hello', 8, True, -1000000.4, 'hello', 8]
#result = without_duplicates(my_list)
#print(result)