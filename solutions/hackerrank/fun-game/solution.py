#!/bin/python3

import math
import os
import random
import re
import sys

def funGame(a, b):
    n = len(a)
    combined = []
    for i in range(n):
        combined.append((a[i] + b[i], a[i], b[i]))

    # Sort by the sum a[i] + b[i] in descending order
    combined.sort(key=lambda x: x[0], reverse=True)

    score_p1 = 0
    score_p2 = 0

    for i in range(n):
        if i % 2 == 0:
            # P1's turn: P1 wants to maximize their own score, which equivalently
            # greedily picks the largest (a[i] + b[i]) and takes a[i]
            score_p1 += combined[i][1]
        else:
            # P2's turn
            score_p2 += combined[i][2]

    if score_p1 > score_p2:
        return "First"
    elif score_p2 > score_p1:
        return "Second"
    else:
        return "Tie"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        a = list(map(int, input().rstrip().split()))

        b = list(map(int, input().rstrip().split()))

        result = funGame(a, b)

        fptr.write(result + '\n')

    fptr.close()
