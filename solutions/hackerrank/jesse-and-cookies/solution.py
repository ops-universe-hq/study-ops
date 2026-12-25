#!/bin/python3

import math
import os
import random
import re
import sys
import heapq

#
# Complete the 'cookies' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY A
#

def cookies(k, A):
    heapq.heapify(A)
    operations = 0

    while len(A) > 0 and A[0] < k:
        if len(A) < 2:
            return -1

        least1 = heapq.heappop(A)
        least2 = heapq.heappop(A)

        new_sweetness = least1 + 2 * least2
        heapq.heappush(A, new_sweetness)
        operations += 1

    return operations

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    A = list(map(int, input().rstrip().split()))

    result = cookies(k, A)

    fptr.write(str(result) + '\n')

    fptr.close()
