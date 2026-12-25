#!/bin/python3

import math
import os
import random
import re
import sys

def sieve(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(math.isqrt(limit)) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False

    prime_count = [0] * (limit + 1)
    count = 0
    for i in range(1, limit + 1):
        if is_prime[i]:
            count += 1
        prime_count[i] = count
    return prime_count

MAX_N = 100000
prime_counts = sieve(MAX_N)

def sillyGame(n):
    count = prime_counts[n]
    if count % 2 == 1:
        return "Alice"
    else:
        return "Bob"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    g = int(input().strip())

    for g_itr in range(g):
        n = int(input().strip())

        result = sillyGame(n)

        fptr.write(result + '\n')

    fptr.close()
