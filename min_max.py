#Assignment 3a
#Author: Fang Zhao
#GitHub username: zhaof
#Description: find the largest and smallest numbers

#Step 1: prompt the user to enter integers

print("How many integers would you like to enter?")
count = int(input())

print(f"Please enter {count} integers.")
num = int(input())

# Step 2: define min and max
min = num
max = num

# Step 3: read the integers in a loop
for i in range(1, count):
    num = int(input())
    if  max < num:
        max = num
    else:
        if min > num:
            min = num

# Step 3: print the results
print("min: " + str(min))
print("max: " + str(max))

