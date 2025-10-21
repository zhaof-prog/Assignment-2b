#Assignment 4a
#Author: Fang Zhao
#GitHub username: zhaof
#Description:
#Note: all functions in all assignments must have a docstring

#write a function
def fall_distance(t):
    """
    Calculate the distance an object falls due to gravity in a given time.

    Parameters:
        t (float): The time in seconds the object has been falling.

    Returns:
        float: The distance in meters that the object has fallen.
    """
    g = 9.8
    d = 0.5 * g * t ** 2
    return d

#Example test (comment out before submission)
#dist = fall_distance(4.5)
#print(dist)
#99.22500000000001