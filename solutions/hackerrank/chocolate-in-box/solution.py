#!/bin/python3

import math
import os
import random
import re
import sys

def chocolateInBox(arr):
    xor_sum = 0
    for x in arr:
        xor_sum ^= x

    if xor_sum == 0:
        return 0

    winning_moves = 0
    for x in arr:
        if (x ^ xor_sum) < x:
            winning_moves += 1

    return winning_moves

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr_count = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = chocolateInBox(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
