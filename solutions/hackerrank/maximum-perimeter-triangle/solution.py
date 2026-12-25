#!/bin/python3

import math
import os
import random
import re
import sys

def maximumPerimeterTriangle(sticks):
    sticks.sort()
    for i in range(len(sticks) - 3, -1, -1):
        a = sticks[i]
        b = sticks[i+1]
        c = sticks[i+2]
        if a + b > c:
            return [a, b, c]
    return [-1]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    sticks = list(map(int, input().rstrip().split()))

    result = maximumPerimeterTriangle(sticks)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
