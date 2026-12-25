#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'funnyString' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def funnyString(s):
    rev_s = s[::-1]

    diffs_s = [abs(ord(s[i]) - ord(s[i-1])) for i in range(1, len(s))]
    diffs_rev = [abs(ord(rev_s[i]) - ord(rev_s[i-1])) for i in range(1, len(rev_s))]

    if diffs_s == diffs_rev:
        return "Funny"
    else:
        return "Not Funny"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        result = funnyString(s)

        fptr.write(result + '\n')

    fptr.close()
