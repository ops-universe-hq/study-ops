#!/bin/python3

import math
import os
import random
import re
import sys

def solve(arr):
    stack = []
    ans = 0
    for h in arr:
        while stack and stack[-1][0] < h:
            stack.pop()
        if stack and stack[-1][0] == h:
            count = stack[-1][1] + 1
            stack[-1] = (h, count)
            ans += count
        else:
            stack.append((h, 0))

    return ans * 2

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr_count = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = solve(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
