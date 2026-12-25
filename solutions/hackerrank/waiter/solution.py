#!/bin/python3

import math
import os
import random
import re
import sys

def get_primes(n):
    primes = []
    candidate = 2
    while len(primes) < n:
        is_prime = True
        for p in primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 1
    return primes

def waiter(number, q):
    primes = get_primes(q)
    answers = []
    A = number

    for i in range(q):
        prime = primes[i]
        B = []
        next_A = []

        while A:
            plate = A.pop()
            if plate % prime == 0:
                B.append(plate)
            else:
                next_A.append(plate)

        while B:
            answers.append(B.pop())

        A = next_A

    while A:
        answers.append(A.pop())

    return answers

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    q = int(first_multiple_input[1])

    number = list(map(int, input().rstrip().split()))

    result = waiter(number, q)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
