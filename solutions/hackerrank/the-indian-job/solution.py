#!/bin/python3

import os
import sys

def indianJob(g, arr):
    total_time = sum(arr)
    if total_time > 2 * g:
        return "NO"

    # We need to find if we can partition arr into two subsets,
    # both of whose sums are <= g.
    # Since sum <= 2*g, if one subset has sum S <= g,
    # the other subset has sum total_time - S <= g.
    # Thus, we just need to check if we can form any subset sum S <= g
    # such that S is as large as possible (or rather, we just need the max possible subset sum <= g).

    target = g
    # Use a bitset / boolean array for subset sum DP
    # To optimize, we can use an integer as a bitmask since sum can be up to 100 * 1000 = 100000,
    # but with Python, a boolean list or set is often fast enough or we can use an integer bitwise operations.
    # Actually, max sum is 100,000, which is small enough for a bitmask integer in Python.

    possible = 1
    for x in arr:
        possible |= (possible << x)

    # We need to check if there is any bit set between 0 and g that can be formed,
    # wait, the bit at index S represents if sum S can be formed.
    # So we check if (possible & (1 << S)) is true for any S <= g.
    # Actually, we want the maximum S <= g such that sum can be formed.
    # If the maximum S <= g, then the remaining sum (total_time - S) will also be <= g
    # because total_time <= 2*g implies total_time - S <= 2*g - S. Since S <= g, total_time - S >= total_time - g.
    # Wait, if total_time <= 2*g, then total_time - g <= g.
    # If we can form S <= g, can we guarantee total_time - S <= g?
    # Not necessarily unless S >= total_time - g.
    # But wait! If we can form ANY subset with sum S, the elements not in that subset form a subset of sum total_time - S.
    # So we need BOTH subset sums to be <= g.
    # That means we need to find if there is a subset sum S such that S <= g AND total_time - S <= g.
    # Which is equivalent to: total_time - g <= S <= g.

    low = total_time - g
    if low < 0:
        low = 0

    for S in range(low, g + 1):
        if (possible & (1 << S)):
            return "YES"

    return "NO"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input())

    for t_itr in range(t):
        ng = input().split()

        n = int(ng[0])

        g = int(ng[1])

        arr = list(map(int, input().rstrip().split()))

        result = indianJob(g, arr)

        fptr.write(result + '\n')

    fptr.close()
