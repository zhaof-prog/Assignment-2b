# Assignment 9b
# Author: Fang Zhao
# GitHub username: zhaof
# Description:
# Part 1: Write a function named dot_prod
# that takes two lists of numbers (vectors)
# as arguments and returns their dot product.
# In the context of matrix operations,
# a vector is just a list of numbers in a specific order.
# Part 2: Write a function named matrix_mult
# that takes two 2D matrices
# (each represented as a list of lists of numbers)
# and returns their matrix product (another list of lists).
# If the number of columns in the first matrix doesn't match
# the number of rows in the second matrix,
# then the two matrices cannot be multiplied
# (at least not in that order) and
# the function should return None.

# Part 1: Dot product

def dot_prod(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total

# Part 2: Matrix multiplication

def matrix_mult(A, B):
    """Return the matrix product A × B, or None if size mismatch."""

    # Dimensions
    rows_A = len(A)
    cols_A = len(A[0])
    rows_B = len(B)
    cols_B = len(B[0])

    # Size check
    if cols_A != rows_B:
        return None

    # Result matrix (rows_A × cols_B)
    result = []

    for i in range(rows_A):
        new_row = []
        for j in range(cols_B):

            # build column j of B
            column_j = []
            for r in range(rows_B):
                column_j.append(B[r][j])

            # compute dot product
            value = dot_prod(A[i], column_j)
            new_row.append(value)

        result.append(new_row)

    return result

# test
# print(dot_prod([-7, 2, 1], [-2, -3, 9]))
# Expected: 17
