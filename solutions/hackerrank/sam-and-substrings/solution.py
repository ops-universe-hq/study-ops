#!/bin/python3

import math
import os
import random
import re
import sys

def substrings(n):
    MOD = 1000000007
    total_sum = 0
    current_sum = 0

    for i in range(len(n)):
        digit = int(n[i])
        current_sum = (current_sum * 10 + digit * (i + 1)) % MOD
        total_sum = (total_sum + current_sum) % MOD

    return total_sum

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = input()

    result = substrings(n)

    fptr.write(str(result) + '\n')

    fptr.close()
