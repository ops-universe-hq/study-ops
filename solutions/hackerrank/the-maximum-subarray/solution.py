#!/bin/python3

import math
import os
import random
import re
import sys

def maxSubarray(arr):
    max_subarr = arr[0]
    curr_subarr = arr[0]

    for i in range(1, len(arr)):
        curr_subarr = max(arr[i], curr_subarr + arr[i])
        max_subarr = max(max_subarr, curr_subarr)

    max_subseq = 0
    max_elem = max(arr)

    if max_elem < 0:
        max_subseq = max_elem
    else:
        for x in arr:
            if x > 0:
                max_subseq += x

    return [max_subarr, max_subseq]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = maxSubarray(arr)

        fptr.write(' '.join(map(str, result)))
        fptr.write('\n')

    fptr.close()
