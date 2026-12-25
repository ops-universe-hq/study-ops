#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'stringReduction' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def stringReduction(s):
    counts = [s.count('a'), s.count('b'), s.count('c')]

    if counts[0] == len(s) or counts[1] == len(s) or counts[2] == len(s):
        return len(s)

    if all(c % 2 != 0 for c in counts) or all(c % 2 == 0 for c in counts):
        return 2
    else:
        return 1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        s = input()

        result = stringReduction(s)

        fptr.write(str(result) + '\n')

    fptr.close()
