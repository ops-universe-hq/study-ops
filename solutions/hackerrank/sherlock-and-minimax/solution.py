#!/bin/python3

import math
import os
import random
import re
import sys

def sherlockAndMinimax(arr, p, q):
    arr.sort()

    max_min_val = -1
    best_m = -1

    candidates = set()
    candidates.add(p)
    candidates.add(q)

    for i in range(len(arr) - 1):
        mid = (arr[i] + arr[i+1]) // 2
        candidates.add(mid)
        candidates.add(mid + 1)
        candidates.add(mid - 1)

    for m in candidates:
        if p <= m <= q:
            min_dist = min(abs(x - m) for x in arr)
            if min_dist > max_min_val:
                max_min_val = min_dist
                best_m = m
            elif min_dist == max_min_val:
                if best_m == -1 or m < best_m:
                    best_m = m

    return best_m

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    first_multiple_input = input().rstrip().split()

    p = int(first_multiple_input[0])

    q = int(first_multiple_input[1])

    result = sherlockAndMinimax(arr, p, q)

    fptr.write(str(result) + '\n')

    fptr.close()
