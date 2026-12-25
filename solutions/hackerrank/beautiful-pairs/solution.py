#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

def beautifulPairs(A, B):
    count_a = Counter(A)
    count_b = Counter(B)

    common = 0
    for num in count_a:
        common += min(count_a[num], count_b[num])

    if common < len(A):
        return common + 1
    else:
        return common - 1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    A = list(map(int, input().rstrip().split()))

    B = list(map(int, input().rstrip().split()))

    result = beautifulPairs(A, B)

    fptr.write(str(result) + '\n')

    fptr.close()
