#!/bin/python3

import math
import os
import random
import re
import sys

def get_prime_factors_count(n):
    count = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            count += 1
            n //= d
        d += 1
    if n > 1:
        count += 1
    return count

def towerBreakers(arr):
    total_nim_sum = 0
    for x in arr:
        total_nim_sum ^= get_prime_factors_count(x)

    if total_nim_sum != 0:
        return 1
    else:
        return 2

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = towerBreakers(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
