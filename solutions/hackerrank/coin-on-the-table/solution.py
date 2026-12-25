#!/bin/python3

import math
import os
import random
import re
import sys

def coinOnTheTable(m, k, board):
    n = len(board)
    INF = float('inf')
    dp = [[INF] * m for _ in range(n)]
    dp[0][0] = 0

    target = None
    for r in range(n):
        for c in range(m):
            if board[r][c] == '*':
                target = (r, c)
                break
        if target:
            break

    dirs = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

    for t in range(k):
        next_dp = [[INF] * m for _ in range(n)]
        for r in range(n):
            for c in range(m):
                cost = dp[r][c]
                if cost == INF:
                    continue

                # If target is already reached at some point, it stays there.
                # Actually, the problem says when the coin reaches '*', it stays there permanently.
                if (r, c) == target:
                    if cost < next_dp[r][c]:
                        next_dp[r][c] = cost
                    continue

                curr_char = board[r][c]
                for ch, (dr, dc) in dirs.items():
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m:
                        change = 0 if curr_char == ch else 1
                        if cost + change < next_dp[nr][nc]:
                            next_dp[nr][nc] = cost + change

        dp = next_dp

    ans = dp[target[0]][target[1]]
    return ans if ans != INF else -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    k = int(first_multiple_input[2])

    board = []

    for _ in range(n):
        board_item = input()
        board.append(board_item)

    result = coinOnTheTable(m, k, board)

    fptr.write(str(result) + '\n')

    fptr.close()
