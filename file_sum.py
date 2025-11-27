# Assignment 10a
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Write a function named file_sum that
# takes as a parameter the name of a text file that
# contains a list of numbers, one to a line.

def file_sum(filename):
    total = 0.0   # float accumulator for the sum

    # read the file
    with open(filename, 'r') as infile:
        for line in infile:
            line = line.strip()
            if line != "":
                total += float(line)

    # write the result to sum.txt
    with open('sum.txt', 'w') as outfile:
        outfile.write(str(total))
