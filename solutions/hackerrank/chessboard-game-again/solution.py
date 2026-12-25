#!/bin/python3

import math
import os
import random
import re
import sys

def chessboardGame(coins):
    # Compute the nim-value (grundy value) for each cell using memoization
    memo = {}

    def get_grundy(x, y):
        if (x, y) in memo:
            return memo[(x, y)]

        # Possible moves:
        # 1. (x-2, y+1)
        # 2. (x-2, y-1)
        # 3. (x+1, y-2)
        # 4. (x-1, y-2)
        next_moves = [
            (x - 2, y + 1),
            (x - 2, y - 1),
            (x + 1, y - 2),
            (x - 1, y - 2)
        ]

        reachable_grundy = set()
        for nx, ny in next_moves:
            if 1 <= nx <= 15 and 1 <= ny <= 15:
                reachable_grundy.add(get_grundy(nx, ny))

        # Find the mex (minimum excluded value)
        g = 0
        while g in reachable_grundy:
            g += 1

        memo[(x, y)] = g
        return g

    total_xor = 0
    for coin in coins:
        x, y = coin[0], coin[1]
        total_xor ^= get_grundy(x, y)

    if total_xor != 0:
        return "First"
    else:
        return "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        k = int(input().strip())

        coins = []

        for _ in range(k):
            coins.append(list(map(int, input().rstrip().split())))

        result = chessboardGame(coins)

        fptr.write(result + '\n')

    fptr.close()
