#!/bin/python3

import math
import os
import random
import re
import sys

def equalStacks(h1, h2, h3):
    s1, s2, s3 = sum(h1), sum(h2), sum(h3)

    from collections import deque
    q1 = deque(h1)
    q2 = deque(h2)
    q3 = deque(h3)

    while s1 != s2 or s2 != s3:
        if s1 >= s2 and s1 >= s3:
            s1 -= q1.popleft()
        elif s2 >= s1 and s2 >= s3:
            s2 -= q2.popleft()
        elif s3 >= s1 and s3 >= s2:
            s3 -= q3.popleft()

    return s1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n1 = int(first_multiple_input[0])

    n2 = int(first_multiple_input[1])

    n3 = int(first_multiple_input[2])

    h1 = list(map(int, input().rstrip().split()))

    h2 = list(map(int, input().rstrip().split()))

    h3 = list(map(int, input().rstrip().split()))

    result = equalStacks(h1, h2, h3)

    fptr.write(str(result) + '\n')

    fptr.close()
