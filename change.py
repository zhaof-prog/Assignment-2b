#Assignment 2c
#Author: Fang Zhao
#GitHub username: zhaof
#Description: how many of each type of coin would represent

#Step 1: asks the user for a (integer) number of cents
print("Please enter an amount in cents less than a dollar.")
#87
#Step 2: change the cents to the fest total number of each type of coin
cents = int(input())
quarter = int(cents // 25)
cents = cents % 25
dime = int(cents // 10)
cents = cents % 10
nickel = int(cents // 5)
cents = cents % 5
penny = cents
#Step 3: print the amount of each type of coin
print("Your change will be:")
print("Q: " + str(quarter))
print("D: " + str(dime))
print("N: " + str(nickel))
print("P: " + str(penny))
#Q: 3
#D: 1
#N: 0
#p: 2