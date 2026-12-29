#!/bin/python3

import math
import os
import random
import re
import sys

def kaprekarNumbers(p, q):
    result = []
    for n in range(p, q + 1):
        d = len(str(n))
        sq = str(n ** 2)
        r = sq[-d:]
        l = sq[:-d]

        left_val = int(l) if l != '' else 0
        right_val = int(r) if r != '' else 0

        if left_val + right_val == n:
            result.append(str(n))

    if result:
        print(" ".join(result))
    else:
        print("INVALID RANGE")

if __name__ == '__main__':
    p = int(input().strip())

    q = int(input().strip())

    kaprekarNumbers(p, q)
