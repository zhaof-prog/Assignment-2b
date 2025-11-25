# Assignment 9a
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Write a function named count_letters that takes a string
# as a parameter and returns a dictionary
# that tabulates how many of each letter is in that string.

def count_letters(s):
    """Return a dictionary counting the letters in s.
    Keys are uppercase letters, values are counts.
    Non-letter characters are ignored.
    """
    counts = {}

    for ch in s:
        # Check if ch is a letter without using isalpha()
        if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
            upper_ch = ch.upper()
            if upper_ch in counts:
                counts[upper_ch] += 1
            else:
                counts[upper_ch] = 1

    return counts

# test
#print(count_letters("AaBb"))
# {'A': 2, 'B': 2}

#print(count_letters("Hi, CS 161!!!"))
# {'H': 1, 'I': 2, 'C': 1, 'S': 1}

#print(count_letters("AaBb"))
# Expected: {'A': 2, 'B': 2}

#print(count_letters("Hello, World!"))
# Expected: {'H': 1, 'E': 1, 'L': 3, 'O': 2, 'W': 1, 'R': 1, 'D': 1}

#print(count_letters("12345!!"))
# Expected: {}

#print(count_letters(""))
# Expected: {}

#print(count_letters("Python PYTHON python"))
# Expected: {'P': 3, 'Y': 3, 'T': 3, 'H': 3, 'O': 3, 'N': 3}
