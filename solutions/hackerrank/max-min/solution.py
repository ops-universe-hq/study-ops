#!/bin/python3

import math
import os
import random
import re
import sys

def maxMin(k, arr):
    arr.sort()
    min_unfairness = float('inf')
    for i in range(len(arr) - k + 1):
        unfairness = arr[i + k - 1] - arr[i]
        if unfairness < min_unfairness:
            min_unfairness = unfairness
    return min_unfairness

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    k = int(input().strip())

    arr = []

    for _ in range(n):
        arr_item = int(input().strip())
        arr.append(arr_item)

    result = maxMin(k, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
