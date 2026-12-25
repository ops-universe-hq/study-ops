#!/bin/python3

import math
import os
import random
import re
import sys

def nimbleGame(s):
    res = 0
    for i in range(1, len(s)):
        if s[i] % 2 == 1:
            res ^= i
    return "First" if res != 0 else "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        s = list(map(int, input().rstrip().split()))

        result = nimbleGame(s)

        fptr.write(result + '\n')

    fptr.close()
