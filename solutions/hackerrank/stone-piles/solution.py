import math
import os
import random
import re
import sys

memo = {}

def get_partitions(n, max_val):
    if n == 0:
        yield []
        return
    start = min(n, max_val - 1)
    for i in range(start, 0, -1):
        for p in get_partitions(n - i, i):
            yield [i] + p

def grundy(n):
    if n in memo:
        return memo[n]

    s = set()
    for p in get_partitions(n, n + 1):
        if len(p) <= 1:
            continue
        g = 0
        for x in p:
            g ^= grundy(x)
        s.add(g)

    mex = 0
    while mex in s:
        mex += 1
    memo[n] = mex
    return mex

def stonePiles(arr):
    res = 0
    for x in arr:
        res ^= grundy(x)
    return "ALICE" if res != 0 else "BOB"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = stonePiles(arr)

        fptr.write(result + '\n')

    fptr.close()
