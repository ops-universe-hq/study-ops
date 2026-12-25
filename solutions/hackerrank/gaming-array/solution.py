#!/bin/python3

import math
import os
import random
import re
import sys

def gamingArray(arr):
    moves = 0
    max_val = -1
    for x in arr:
        if x > max_val:
            max_val = x
            moves += 1

    if moves % 2 == 1:
        return 'BOB'
    else:
        return 'ANDY'

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    g = int(input().strip())

    for g_itr in range(g):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = gamingArray(arr)

        fptr.write(result + '\n')

    fptr.close()
