#!/bin/python3

import math
import os
import random
import re
import sys

def arithmeticExpressions(arr):
    n = len(arr)
    # dp[i] will store a boolean array of size 101,
    # representing possible values modulo 101 achievable at index i.
    # To reconstruct the path, we can also store the operations.
    # Since n can be up to 10000, we need an efficient way.
    # Actually, we can store for each modulo 0..100 the previous value or operation,
    # but memory and time are constraints (N=10000, Mod=101).
    # N * 101 states. We can use an array of dictionaries or bitsets/lists.

    # dp[i][v] = prev_v
    # To optimize, we can use a list of dictionaries or list of lists.

    dp = [{} for _ in range(n)]
    dp[0][arr[0] % 101] = (None, None)

    for i in range(1, n):
        x = arr[i]
        curr_dict = dp[i]
        prev_dict = dp[i-1]

        for v in prev_dict:
            # + x
            v_add = (v + x) % 101
            if v_add not in curr_dict:
                curr_dict[v_add] = (v, '+')

            # - x
            v_sub = (v - x) % 101
            if v_sub not in curr_dict:
                curr_dict[v_sub] = (v, '-')

            # * x
            v_mul = (v * x) % 101
            if v_mul not in curr_dict:
                curr_dict[v_mul] = (v, '*')

    # Reconstruct path for target 0
    curr_val = 0
    if curr_val not in dp[n-1]:
        # Problem statement says a solution always exists
        return ""

    ops = []
    for i in range(n - 1, 0, -1):
        prev_v, op = dp[i][curr_val]
        ops.append(op)
        curr_val = prev_v

    ops.reverse()

    result = []
    for i in range(n - 1):
        result.append(str(arr[i]))
        result.append(ops[i])
    result.append(str(arr[n - 1]))

    return "".join(result)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = arithmeticExpressions(arr)

    fptr.write(result + '\n')

    fptr.close()
