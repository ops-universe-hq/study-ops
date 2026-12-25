#!/bin/python3

import math
import os
import random
import re
import sys

def unboundedKnapsack(k, arr):
    dp = [False] * (k + 1)
    dp[0] = True

    for i in range(1, k + 1):
        for x in arr:
            if i - x >= 0 and dp[i - x]:
                dp[i] = True
                break

    for i in range(k, -1, -1):
        if dp[i]:
            return i

    return 0

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for _ in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        k = int(first_multiple_input[1])

        arr = list(map(int, input().rstrip().split()))

        result = unboundedKnapsack(k, arr)

        fptr.write(str(result) + '\n')

    fptr.close()
