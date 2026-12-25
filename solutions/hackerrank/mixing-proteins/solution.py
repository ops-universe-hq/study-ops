#!/bin/python3

import math
import os
import random
import re
import sys

def pmix(s, k):
    mapping = {'A': 0, 'B': 1, 'C': 2, 'D': 3}
    inv_mapping = {0: 'A', 1: 'B', 2: 'C', 3: 'D'}

    arr = [mapping[c] for c in s]
    n = len(arr)

    p = 0
    while (1 << p) <= k:
        if (k & (1 << p)):
            shift = (1 << p) % n
            if shift != 0:
                shifted = arr[shift:] + arr[:shift]
                arr = [a ^ b for a, b in zip(arr, shifted)]
        p += 1

    return ''.join(inv_mapping[x] for x in arr)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    s = input()

    result = pmix(s, k)

    fptr.write(result + '\n')

    fptr.close()
