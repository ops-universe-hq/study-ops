#!/bin/python3

import math
import os
import random
import re
import sys

def count_ones_upto_non_negative(n):
    if n < 0:
        return 0
    n += 1
    total = 0
    for i in range(32):
        block_size = 1 << (i + 1)
        full_blocks = n // block_size
        total += full_blocks * (block_size // 2)
        remainder = n % block_size
        total += max(0, remainder - (block_size // 2))
    return total

def f(n):
    # n is between -2^31 and 2^31 - 1
    # We want the total number of 1s in the 32-bit two's complement representation of integers from 0 to n (if n >= 0) or from -2^31 to n (if n < 0).
    if n < -2**31:
        return 0
    if n > 2**31 - 1:
        n = 2**31 - 1

    if n >= 0:
        # Sum from 0 to n, plus all 1s from -2^31 to -1.
        # From -2^31 to -1, the unsigned values go from 2^31 to 2^32 - 1.
        neg_ones = count_ones_upto_non_negative(2**32 - 1) - count_ones_upto_non_negative(2**31 - 1)
        return neg_ones + count_ones_upto_non_negative(n)
    else:
        # From -2^31 to n (where n < 0)
        # Unsigned values go from 2^31 to n + 2^32
        return count_ones_upto_non_negative(n + 2**32) - count_ones_upto_non_negative(2**31 - 1)

def twosCompliment(a, b):
    if a > b:
        a, b = b, a
    return f(b) - f(a - 1)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        a = int(first_multiple_input[0])

        b = int(first_multiple_input[1])

        result = twosCompliment(a, b)

        fptr.write(str(result) + '\n')

    fptr.close()
