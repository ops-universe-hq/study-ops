#!/bin/python3

import math
import os
import random
import re
import sys

def countArray(n, k, x):
    MOD = 1000000007

    # Base cases for length 1
    # If the array has only 1 element, it must be 1.
    # If x == 1, there is 1 way ([1]).
    # If x != 1, there are 0 ways.
    if n == 1:
        return 1 if x == 1 else 0

    # Let A[i] be the number of valid arrays of length i ending in 1.
    # Let B[i] be the number of valid arrays of length i ending in any value other than 1.

    # For length 2:
    # If we end in 1, the previous element could be any of the k-1 elements other than 1. So A[2] = k - 1.
    # If we end in something other than 1 (say value v != 1), the previous element could be 1 (1 way)
    # or one of the other k-2 elements (k-2 ways). Total ways to choose previous = 1 + (k-2) = k - 1.
    # Wait, let's trace carefully:
    # A[i]: ends with 1. Next element can be any of the k-1 non-1 elements.
    # B[i]: ends with something != 1.
    #   - If current is 1, previous could be any of k-1 elements (all non-1). Thus A transitions to B with weight k-1.
    #   - If current is v != 1, previous could be 1 (1 way) or any of the k-2 other non-1 elements (k-2 ways).
    #     So B transitions to A with weight 1, and B transitions to B with weight k-2.

    # Let's use standard DP:
    # ends_with_1 = number of ways to end in 1
    # ends_with_not_1 = number of ways to end in any single specific element other than 1

    # Actually, tracking two states:
    # 1. Array ends with 1 (let's call count `ans1`)
    # 2. Array ends with x != 1 (let's call count `ansNot1`)

    # For length 2:
    # If x == 1:
    #   ends with 1: not possible for length 2 with distinct consecutive elements starting at 1?
    #   Wait, array starts at 1 and ends at x. If n=2 and x=1, start=1, end=1, but consecutive must be distinct,
    #   so length 2 cannot have start=1 and end=1.
    # Let's derive general DP:

    # Let `same` be the number of valid arrays of length i ending with 1.
    # Let `diff` be the number of valid arrays of length i ending with any specific value != 1.

    # Initialization for n = 2:
    # valid arrays of length 2: [1, v] where v != 1. There are k-1 such arrays.
    # Each ends with some v != 1. So `diff` = 1 for each v != 1.
    # `same` = 0 (since start is 1, end cannot be 1 for length 2).

    same = 0
    diff = 1

    for i in range(3, n + 1):
        next_same = (diff * (k - 1)) % MOD
        next_diff = (same + diff * (k - 2)) % MOD
        same = next_same
        diff = next_diff

    if x == 1:
        return same
    else:
        return diff

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    x = int(first_multiple_input[2])

    answer = countArray(n, k, x)

    fptr.write(str(answer) + '\n')

    fptr.close()
