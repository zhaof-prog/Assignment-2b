# Assignment 6
# Author: Fang Zhao
# GitHub username: zhaof
# Description: a function called word_length_std_dev
# that takes as a parameter a string
# and returns the sample standard deviation
# of the lengths of the words in that string

def word_length_std_dev(text):
    """
    Returns the sample standard deviation of the lengths of words in the given text.
    Words are separated by spaces with no punctuation.
    """

    # Step 1: Split the text into a list of words
    words = text.split()

    # Step 2: If there are fewer than 2 words, return 0.0
    if len(words) < 2:
        return 0.0

    # Step 3: Make a list of each word’s length
    lengths = []
    for word in words:
        lengths.append(len(word))

    # Step 4: Find the average (mean) length
    total = 0
    for number in lengths:
        total = total + number
    mean = total / len(lengths)

    # Step 5: Find the squared difference from the mean for each length
    squared_differences = []
    for number in lengths:
        difference = number - mean
        squared = difference ** 2
        squared_differences.append(squared)

    # Step 6: Add up all the squared differences
    total_squared_diff = 0
    for value in squared_differences:
        total_squared_diff = total_squared_diff + value

    # Step 7: Divide by (N - 1) because it’s a *sample* standard deviation
    variance = total_squared_diff / (len(lengths) - 1)

    # Step 8: Take the square root to get the standard deviation
    standard_deviation = variance ** 0.5

    # Step 9: Return the result
    return standard_deviation


# Example tests (comment these out before submission)
#print(word_length_std_dev("There is wisdom in turning as often as possible from the familiar to the unfamiliar"))
#print(word_length_std_dev("eye ear cat dog pig"))
#print(word_length_std_dev("hello"))
#print(word_length_std_dev("a hippopotamus"))
#print(word_length_std_dev(""))
#print(word_length_std_dev("antidisestablishmentarianism pneumonoultramicroscopicsilicovolcanoconiosis"))
#print(word_length_std_dev("cat   dog  elephant"))
#print(word_length_std_dev("cat dog elephant"))
#print(word_length_std_dev("we love python"))
#print(word_length_std_dev("          we love python"))

