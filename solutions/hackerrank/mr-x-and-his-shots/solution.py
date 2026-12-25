#!/bin/python3

import math
import os
import random
import re
import sys
from bisect import bisect_left, bisect_right

def solve(shots, players):
    a_starts = sorted([s[0] for s in shots])
    b_ends = sorted([s[1] for s in shots])

    total_strength = 0
    n = len(shots)

    for c, d in players:
        idx1 = bisect_right(a_starts, d)
        idx2 = bisect_left(b_ends, c)

        stopped = idx1 - idx2
        total_strength += stopped

    return total_strength

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    shots = []

    for _ in range(n):
        shots.append(list(map(int, input().rstrip().split())))

    players = []

    for _ in range(m):
        players.append(list(map(int, input().rstrip().split())))

    result = solve(shots, players)

    fptr.write(str(result) + '\n')

    fptr.close()
