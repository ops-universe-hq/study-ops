#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'permutationEquation' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY p as parameter.
#

def permutationEquation(p):
    # Create a mapping from value to its 1-based index
    pos = {}
    for i, val in enumerate(p):
        pos[val] = i + 1

    result = []
    # For each x from 1 to n, we need to find y such that p(p(y)) = x
    # This is equivalent to finding y such that p(y) = pos[x], which means y = pos[pos[x]]
    n = len(p)
    for x in range(1, n + 1):
        y = pos[pos[x]]
        result.append(y)

    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    p = list(map(int, input().rstrip().split()))

    result = permutationEquation(p)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
