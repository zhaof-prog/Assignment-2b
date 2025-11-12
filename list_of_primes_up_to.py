# Assignment 7a
# Author: Fang Zhao
# GitHub username: zhaof
# Description: Write a function named list_of_primes_up_to
# that takes one integer argument - the limit - and returns a list of all
# primes up to and including the limit.
# The parameter should have a default argument of 100.

def list_of_primes_up_to(limit = 100):

    # 1. Initialize list of booleans
    primes = [True] * (limit + 1)
    primes[0] = False # 0 is not prime
    primes[1] = False # 1 is not prime

    # 2. Eliminate multiples of 2
    for i in range(4, limit + 1, 2): # start at 4, step by 2
        primes[i] = False

    # 3. Sieve using successive divisors
    divisor = 3
    while divisor ** 2 <= limit:
        if primes[divisor]:  # if divisor is still True, it's prime
            for i in range(divisor * divisor, limit + 1, divisor):
                primes[i] = False
        divisor += 2  # skip even numbers (since they’re already eliminated)

    # 4. Extract the primes:
    result = []

    for i in range(limit + 1):
        if primes[i]:  # check if primes[i] is True
            result.append(i)  # add i to the list

    # 5. Return the list of all primes up to and including the limit
    return result

# test
#print(list_of_primes_up_to(1000))
