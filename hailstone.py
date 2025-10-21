#Assignment 4c
#Author: Fang Zhao
#GitHub username: zhaof
#Description: Hailstone sequence
#Note: all functions in all assignments must have a docstring

#Step 1: Write a function named hailstone
#that takes a positive integer parameter
#as the initial number of a hailstone sequence
#and returns how many steps it takes to reach 1

def hailstone(num):
    """

    Return the number of steps it takes for a hailstone number to reach 1

    Parameters:
        num (int): The starting positive integer of the hailstone sequence.

    Returns:
        int: The number of steps it takes to reach 1

    """
    steps = 0

#Step 2: Keep looping until we reach 1 (as a part of step 1)

    while num != 1:
        if num % 2 == 0:
            num = num // 2 # even number: divide by 2
        else:
            num = 3 * num + 1 # odd number: multiply by 3 and add 1
        steps += 1

    return steps

#Step 3: Example test (comment out before submission)
#answer = hailstone(1000)
#print(answer)
#111