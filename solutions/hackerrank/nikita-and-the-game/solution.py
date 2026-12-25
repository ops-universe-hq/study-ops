#!/bin/python3

import math
import os
import random
import re
import sys

def arraySplitting(arr):
    total_sum = sum(arr)

    def solve(sub_arr):
        if not sub_arr:
            return 0
        s = sum(sub_arr)
        if s == 0:
            # If the sum is 0, we can split anywhere an empty or zero sum occurs,
            # but standard partition requires non-empty parts.
            # If sum is 0 and length > 1, we can split it.
            # Actually, if sum is 0, any split gives left_sum = 0, right_sum = 0.
            # We can pick either left or right. Both have sum 0.
            # The maximum splits of an array of all zeros of length L is L - 1.
            return len(sub_arr) - 1

        if s % 2 != 0:
            return 0

        target = s // 2
        curr = 0
        split_idx = -1
        for i in range(len(sub_arr) - 1):
            curr += sub_arr[i]
            if curr == target:
                split_idx = i
                break

        if split_idx == -1:
            return 0

        left = sub_arr[:split_idx + 1]
        right = sub_arr[split_idx + 1:]

        return 1 + max(solve(left), solve(right))

    return solve(arr)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = arraySplitting(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
