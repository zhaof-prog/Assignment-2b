#Assignment 3c
#Author: Fang Zhao
#GitHub username: zhaof
#Description: guess the number

# Step 1: prompt a user to enter an integer for players to guess
print("Enter the integer for the player to guess.")
target = int(input())

# Step 2: prompt the players to guess
print("Enter your guess.")
guess = int(input())

# Step 3: find count to keep track of number of guesses
count = 1

# Step 4: loop until the guess is correct
while guess != target:
    if guess < target:
        print("Too low - try again:")
        guess = int(input())
    else:
        print("Too high - try again:")
        guess = int(input())
    count += 1

# Step 5: print the result
if count == 1:
    print("You guessed it in 1 try.")
else:
    print("You guessed it in", count, "tries.")