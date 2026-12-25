#!/bin/python3

import math
import os
import random
import re
import sys

def minimumDistances(a):
    last_seen = {}
    min_dist = float('inf')

    for i, val in enumerate(a):
        if val in last_seen:
            dist = i - last_seen[val]
            if dist < min_dist:
                min_dist = dist
        last_seen[val] = i

    return min_dist if min_dist != float('inf') else -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = minimumDistances(a)

    fptr.write(str(result) + '\n')

    fptr.close()
