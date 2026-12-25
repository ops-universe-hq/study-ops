#!/bin/python3

import math
import os
import random
import re
import sys

def playWithWords(s):
    n = len(s)
    if n < 2:
        return 0

    dp = [[0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                if length == 2:
                    dp[i][j] = 2
                else:
                    dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

    left_max = [0] * n
    right_max = [0] * n

    for i in range(n):
        left_max[i] = dp[0][i]
    for i in range(1, n):
        left_max[i] = max(left_max[i], left_max[i - 1])

    for i in range(n - 1, -1, -1):
        right_max[i] = dp[i][n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i], right_max[i + 1])

    max_score = 0
    for i in range(n - 1):
        score = left_max[i] * right_max[i + 1]
        if score > max_score:
            max_score = score

    return max_score

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = playWithWords(s)

    fptr.write(str(result) + '\n')

    fptr.close()
