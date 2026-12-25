#!/bin/python3

import math
import os
import random
import re
import sys

def counterGame(n):
    turns = 0
    while n > 1:
        # Check if n is a power of 2
        if (n & (n - 1)) == 0:
            n //= 2
        else:
            # Find the highest power of 2 less than n
            p = 1
            while p < n:
                p <<= 1
            p >>= 1
            n -= p
        turns += 1

    if turns % 2 == 1:
        return "Louise"
    else:
        return "Richard"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = counterGame(n)

        fptr.write(result + '\n')

    fptr.close()
