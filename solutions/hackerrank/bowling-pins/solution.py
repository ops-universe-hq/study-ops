#!/bin/python3

import math
import os
import random
import re
import sys

def isWinning(n, config):
    # This is an impartial game that can be analyzed using the Sprague-Grundy theorem.
    # Knocking down 1 pin of a contiguous block of length L splits it into lengths i and L - 1 - i.
    # Knocking down 2 adjacent pins of a block of length L splits it into lengths i and L - 2 - i.

    # Precompute Grundy values (Nim-values) up to n.
    # Max length is n.
    g = [0] * (n + 1)
    for length in range(1, n + 1):
        s = set()
        # Move 1: remove 1 pin at position i (0-indexed)
        for i in range(length):
            left = i
            right = length - 1 - i
            s.add(g[left] ^ g[right])

        # Move 2: remove 2 adjacent pins at position i, i+1
        for i in range(length - 1):
            left = i
            right = length - 2 - i
            s.add(g[left] ^ g[right])

        # Find mex
        mex = 0
        while mex in s:
            mex += 1
        g[length] = mex

    # The config is separated by 'X' into blocks of 'I's.
    # The XOR sum of the Grundy values of all blocks gives the overall game value.
    blocks = config.split('X')
    total_xor = 0
    for block in blocks:
        L = len(block)
        if L > 0:
            total_xor ^= g[L]

    if total_xor != 0:
        return "WIN"
    else:
        return "LOSE"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        config = input()

        result = isWinning(n, config)

        fptr.write(result + '\n')

    fptr.close()
