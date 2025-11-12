# Assignment 7b
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Write a recursive function named multiply
# that takes two positive integers as parameters
# and returns the product of those two numbers
# (the result from multiplying them together).

# def function
def multiply(a, b):
    """Return the product of a and b using recursion (no loops)."""

    # Base case
    if b == 1:
        return a

    # Recursive case
    return a + multiply(a, b - 1)

# Test
#print(multiply(7, 4))