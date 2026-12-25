#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

#
# Complete the 'anagram' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def anagram(s):
    if len(s) % 2 != 0:
        return -1

    mid = len(s) // 2
    s1 = s[:mid]
    s2 = s[mid:]

    c1 = Counter(s1)
    c2 = Counter(s2)

    # Calculate how many characters in s1 need to be changed
    # to match the counts in s2.
    # Specifically, sum the differences where c1[char] > c2[char].
    diff = 0
    for char in c1:
        if c1[char] > c2[char]:
            diff += c1[char] - c2[char]

    return diff

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        result = anagram(s)

        fptr.write(str(result) + '\n')

    fptr.close()
