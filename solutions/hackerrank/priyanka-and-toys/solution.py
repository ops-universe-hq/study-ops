import math
import os
import random
import re
import sys

def toys(w):
    w.sort()
    containers = 0
    i = 0
    n = len(w)
    while i < n:
        containers += 1
        min_weight = w[i]
        max_allowed = min_weight + 4
        while i < n and w[i] <= max_allowed:
            i += 1
    return containers

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    w = list(map(int, input().rstrip().split()))

    result = toys(w)

    fptr.write(str(result) + '\n')

    fptr.close()
