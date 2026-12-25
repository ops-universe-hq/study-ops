#!/bin/python3

import math
import os
import random
import re
import sys

def pylons(k, arr):
    n = len(arr)
    plants = 0
    i = 0

    while i < n:
        # Find the rightmost possible position to place a plant that can cover city i
        # A plant at index `p` can cover up to `p + k - 1`.
        # We need `p + k - 1 >= i`, so `p >= i - k + 1`.
        # Also, the plant must be within range of the current uncovered city `i`,
        # meaning `p <= i + k - 1`.

        target = min(i + k - 1, n - 1)
        found = -1

        for j in range(target, i - k, -1):
            if j < 0:
                break
            if arr[j] == 1:
                found = j
                break

        if found == -1:
            return -1

        plants += 1
        # The plant at `found` covers up to `found + k - 1`.
        # The next uncovered city will be at `found + k`.
        i = found + k

    return plants

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = pylons(k, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
