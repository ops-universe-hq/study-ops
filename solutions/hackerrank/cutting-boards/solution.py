#!/bin/python3

import math
import os
import random
import re
import sys

def boardCutting(cost_y, cost_x):
    cost_y.sort(reverse=True)
    cost_x.sort(reverse=True)

    MOD = 10**9 + 7

    i = 0
    j = 0
    h_segments = 1
    v_segments = 1
    total_cost = 0

    while i < len(cost_y) and j < len(cost_x):
        if cost_y[i] >= cost_x[j]:
            total_cost = (total_cost + cost_y[i] * v_segments) % MOD
            h_segments += 1
            i += 1
        else:
            total_cost = (total_cost + cost_x[j] * h_segments) % MOD
            v_segments += 1
            j += 1

    while i < len(cost_y):
        total_cost = (total_cost + cost_y[i] * v_segments) % MOD
        h_segments += 1
        i += 1

    while j < len(cost_x):
        total_cost = (total_cost + cost_x[j] * h_segments) % MOD
        v_segments += 1
        j += 1

    return total_cost

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        m = int(first_multiple_input[0])

        n = int(first_multiple_input[1])

        cost_y = list(map(int, input().rstrip().split()))

        cost_x = list(map(int, input().rstrip().split()))

        result = boardCutting(cost_y, cost_x)

        fptr.write(str(result) + '\n')

    fptr.close()
