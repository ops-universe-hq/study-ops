#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'cubeSum' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER n
#  2. STRING_ARRAY operations
#

def cubeSum(n, operations):
    # 3D Fenwick Tree (Binary Indexed Tree)
    bit = [[[0] * (n + 1) for _ in range(n + 1)] for _ in range(n + 1)]
    values = {} # To store current values at (x, y, z) for updates

    def update(x, y, z, val):
        i = x
        while i <= n:
            j = y
            while j <= n:
                k = z
                while k <= n:
                    bit[i][j][k] += val
                    k += k & (-k)
                j += j & (-j)
            i += i & (-i)

    def query_single(x, y, z):
        s = 0
        i = x
        while i > 0:
            j = y
            while j > 0:
                k = z
                while k > 0:
                    s += bit[i][j][k]
                    k -= k & (-k)
                j -= j & (-j)
            i -= i & (-i)
        return s

    def query_range(x1, y1, z1, x2, y2, z2):
        return (query_single(x2, y2, z2)
                - query_single(x1 - 1, y2, z2)
                - query_single(x2, y1 - 1, z2)
                - query_single(x2, y2, z1 - 1)
                + query_single(x1 - 1, y1 - 1, z2)
                + query_single(x1 - 1, y2, z1 - 1)
                + query_single(x2, y1 - 1, z1 - 1)
                - query_single(x1 - 1, y1 - 1, z1 - 1))

    results = []
    for op in operations:
        parts = op.split()
        if parts[0] == 'UPDATE':
            x, y, z, w = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
            old_w = values.get((x, y, z), 0)
            diff = w - old_w
            values[(x, y, z)] = w
            if diff != 0:
                update(x, y, z, diff)
        elif parts[0] == 'QUERY':
            x1, y1, z1, x2, y2, z2 = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5]), int(parts[6])
            results.append(query_range(x1, y1, z1, x2, y2, z2))

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    T = int(input().strip())

    for T_itr in range(T):
        first_multiple_input = input().rstrip().split()

        matSize = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        ops = []

        for _ in range(m):
            ops_item = input()
            ops.append(ops_item)

        res = cubeSum(matSize, ops)

        fptr.write('\n'.join(map(str, res)))
        fptr.write('\n')

    fptr.close()
