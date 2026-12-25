#!/bin/python3

import math
import os
import random
import re
import sys

def kFactorization(n, A):
    A.sort(reverse=True)

    memo = {}

    def dfs(current):
        if current == 1:
            return [1]
        if current in memo:
            return memo[current]

        best = None
        for a in A:
            if current % a == 0:
                res = dfs(current // a)
                if res is not None:
                    if best is None or len(res) + 1 < len(best):
                        best = res + [current]
                    elif len(res) + 1 == len(best):
                        candidate = res + [current]
                        if candidate < best:
                            best = candidate

        memo[current] = best
        return best

    ans = dfs(n)
    if ans is None:
        return [-1]
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    A = list(map(int, input().rstrip().split()))

    result = kFactorization(n, A)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
