#Assignment 4b
#Author: Fang Zhao
#GitHub username: zhaof
#Description: Fibonacci sequence
#Note: all functions in all assignments must have a docstring

#Step 1: Write a function named fib that fakes a positive integer parameter
#and returns the number at that position of the Fibonacci sequence

def fib(num):
    """
    Return the nth number in the Fibonacci sequence using a loop.

    Parameters:
        num (int): The position in the Fibonacci sequence (must be a positive integer).

    Returns:
        int: The Fibonacci number at position n.
    """
    if num <= 0:
        return None

    if num == 1 or num == 2:
        return 1

    prev1 = 1 #(num-1)th Fibonacci number
    prev2 = 1 #(num-2)th Fibonacci number

    for i in range(3, num+1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1

#Step 2: Example test (comment out before submission)
#term = fib(17)
#print(term)
#1597