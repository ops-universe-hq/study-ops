#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'saveThePrisoner' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER m
#  3. INTEGER s
#

def saveThePrisoner(n, m, s):
    # Calculate the effective starting position using modulo arithmetic
    # The distribution wraps around every n prisoners.
    # We need to find which prisoner gets the m-th candy.
    # If we start at 's', the first candy goes to (s % n), but since chairs are 1-indexed,
    # we adjust: effective_start = (s - 1) % n + 1
    # Then the position of the m-th candy is: (effective_start + (m - 1)) % n + 1

    # Alternatively, simpler logic:
    # The starting index (0-based) is s-1.
    # After m-1 steps, the index is (s-1 + m-1) % n = (s + m - 2) % n
    # Convert back to 1-based: result = (s + m - 2) % n + 1

    return (s + m - 2) % n + 1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        s = int(first_multiple_input[2])

        result = saveThePrisoner(n, m, s)

        fptr.write(str(result) + '\n')

    fptr.close()
