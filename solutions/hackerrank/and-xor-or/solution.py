#!/bin/python3

import math
import os
import random
import re
import sys

def andXorOr(a):
    stack = []
    max_val = 0
    for x in a:
        while stack:
            # When we consider x, the pairs formed with elements in stack
            # will have x as one of the elements (either M1 or M2).
            # The top of the stack is the previous smaller element or we can maintain
            # a monotonic stack to find the smallest and next smallest.
            # Actually, standard formula simplification:
            # Let M1 be the smallest and M2 be the second smallest in range [L, R].
            # It turns out the expression simplifies to M1 ^ M2. Wait, let's verify.
            # Expression: (((M1 & M2) ^ (M1 | M2)) & (M1 ^ M2))
            # Note that (M1 & M2) ^ (M1 | M2) = M1 ^ M2.
            # So the expression is (M1 ^ M2) & (M1 ^ M2) = M1 ^ M2.
            # Thus, we just need to maximize M1 ^ M2 for any valid range [L, R],
            # where M1 and M2 are the smallest and second smallest.
            max_val = max(max_val, stack[-1] ^ x)
            if stack[-1] < x:
                break
            stack.pop()
        stack.append(x)

    # Also need to check pairs where stack elements are popped without breaking
    # Wait, the monotonic stack approach:
    stack = []
    for x in a:
        while stack and stack[-1] > x:
            stack.pop()
        if stack:
            max_val = max(max_val, stack[-1] ^ x)
        stack.append(x)

    # Wait, standard monotonic stack for this problem:
    stack = []
    ans = 0
    for x in a:
        while stack:
            ans = max(ans, stack[-1] ^ x)
            if stack[-1] < x:
                break
            stack.pop()
        stack.append(x)
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    a_count = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = andXorOr(a)

    fptr.write(str(result) + '\n')

    fptr.close()
