#!/bin/python3

import math
import os
import random
import re
import sys

def palindromeIndex(s):
    def is_palindrome(sub):
        return sub == sub[::-1]

    n = len(s)
    left = 0
    right = n - 1

    while left < right:
        if s[left] == s[right]:
            left += 1
            right -= 1
        else:
            # Try removing left character
            if is_palindrome(s[left+1:right+1]):
                return left
            # Try removing right character
            if is_palindrome(s[left:right]):
                return right
            return -1

    return -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        result = palindromeIndex(s)

        fptr.write(str(result) + '\n')

    fptr.close()
