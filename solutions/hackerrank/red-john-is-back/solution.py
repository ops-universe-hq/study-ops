#!/bin/python3

import math
import os
import random
import re
import sys

def redJohn(n):
    # Calculate M: number of ways to arrange the wall of size 4 x n
    # Using 1x4 and 4x1 bricks.
    # Let W(n) be the number of ways.
    # If we place the brick horizontally (size 1x4), we need 4 such bricks, which takes 4 rows.
    # Actually, the wall dimensions are 4 x n.
    # Bricks are 4 x 1 or 1 x 4.
    # If we place one 4 x 1 vertically, we cover 1 column of length 4. Remaining: 4 x (n-1).
    # If we place four 1 x 4 horizontally, we cover 4 columns of length 1 stacked on top of each other. Remaining: 4 x (n-4).
    # Therefore, W(n) = W(n-1) + W(n-4) with base cases:
    # W(0) = 1, W(1) = 1, W(2) = 1, W(3) = 1, W(4) = 2.

    if n < 4:
        M = 1
    else:
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            res = dp[i - 1]
            if i >= 4:
                res += dp[i - 4]
            dp[i] = res
        M = dp[n]

    if M <= 1:
        return 0

    # Count primes <= M using Sieve of Eratosthenes
    primes = [True] * (M + 1)
    primes[0] = primes[1] = False
    for p in range(2, int(math.isqrt(M)) + 1):
        if primes[p]:
            for i in range(p * p, M + 1, p):
                primes[i] = False

    return sum(1 for p in range(2, M + 1) if primes[p])

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = redJohn(n)

        fptr.write(str(result) + '\n')

    fptr.close()
