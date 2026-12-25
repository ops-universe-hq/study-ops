#!/bin/python3

import math
import os
import random
import re
import sys

def bricksGame(arr):
    arr.reverse()
    n = len(arr)
    if n <= 3:
        return sum(arr)

    dp = [0] * n
    prefix_sum = [0] * n

    prefix_sum[0] = arr[0]
    for i in range(1, n):
        prefix_sum[i] = prefix_sum[i-1] + arr[i]

    dp[0] = arr[0]
    dp[1] = prefix_sum[1]
    dp[2] = prefix_sum[2]

    for i in range(3, n):
        take1 = arr[i] + (prefix_sum[i-1] - dp[i-1])
        take2 = arr[i] + arr[i-1] + (prefix_sum[i-2] - dp[i-2])
        take3 = arr[i] + arr[i-1] + arr[i-2] + (prefix_sum[i-3] - dp[i-3])

        dp[i] = max(take1, take2, take3)

    return dp[n-1]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = bricksGame(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
