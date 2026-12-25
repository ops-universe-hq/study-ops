#!/bin/python3

import math
import os
import random
import re
import sys

def powerSum(X, N):
    def count_ways(target, current_num):
        power = current_num ** N
        if power == target:
            return 1
        if power > target:
            return 0
        # Include current_num or exclude current_num
        return count_ways(target - power, current_num + 1) + count_ways(target, current_num + 1)

    return count_ways(X, 1)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    X = int(input().strip())

    N = int(input().strip())

    result = powerSum(X, N)

    fptr.write(str(result) + '\n')

    fptr.close()
