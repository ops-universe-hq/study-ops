#!/bin/python3

import math
import os
import random
import re
import sys

def beadOrnaments(b):
    MOD = 10**9 + 7
    n = len(b)
    total_beads = sum(b)

    # If there is only 1 color group
    if n == 1:
        x = b[0]
        # For a single color with x beads, number of trees is x^(x-2)
        if x == 1:
            return 1
        return pow(x, x - 2, MOD)

    cayley_part = 1
    for x in b:
        cayley_part = (cayley_part * pow(x, x - 1, MOD)) % MOD

    tree_part = pow(total_beads, n - 2, MOD)

    ans = (cayley_part * tree_part) % MOD
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        b_count = int(input().strip())

        b = list(map(int, input().rstrip().split()))

        result = beadOrnaments(b)

        fptr.write(str(result) + '\n')

    fptr.close()
