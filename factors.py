#Assignment 3a
#Author: Fang Zhao
#GitHub username: zhaof
# Description: print all the factors

# Step 1: ask the user to enter a positive integer
print("Please enter a positive integer: ")

# Step 2: define variable
num = int(input())

# Step 3: find all the factors through loops
if num == 1:
    print("The factor of", num, "is 1.")
else:
    print("The factors of", num, "are:") #print before loop so won't repeat
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)
