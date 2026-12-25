#!/bin/python3

import math
import os
import random
import re
import sys

def quickSort(arr):
    p = arr[0]
    left = [x for x in arr if x < p]
    equal = [x for x in arr if x == p]
    right = [x for x in arr if x > p]
    return left + equal + right

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = quickSort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
