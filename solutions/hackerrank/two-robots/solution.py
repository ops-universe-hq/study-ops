#!/bin/python3

import math
import os
import random
import re
import sys

def twoRobots(m, queries):
    n = len(queries)
    if n == 0:
        return 0

    # dp[j] = min total distance when the other robot is at position j
    # (and the main robot is at the end position of the previous query).
    # Initially, before any query, no second robot is used. We can represent "second robot not used" with a special key, e.g., None or 0 (since positions are 1 to M).

    dp = {}

    # Process the first query
    a1, b1 = queries[0]
    cost1 = abs(a1 - b1)
    dp[None] = cost1

    prev_b = b1

    for i in range(1, n):
        a, b = queries[i]
        curr_dist = abs(a - b)
        new_dp = {}

        for other, dist in dp.items():
            # Option 1: The main robot (currently at prev_b) takes this query.
            # The other robot stays at `other`.
            cost_main = dist + abs(a - prev_b) + curr_dist
            if other not in new_dp or cost_main < new_dp[other]:
                new_dp[other] = cost_main

            # Option 2: The other robot takes this query.
            # If `other` is None, the second robot hasn't been used yet, so it has 0 travel cost to reach `a`.
            # After taking this query, its new ending position is `b`, and the old main robot (`prev_b`) becomes the "other" robot.
            if other is None:
                cost_other = dist + curr_dist
                new_other = prev_b
                if new_other not in new_dp or cost_other < new_dp[new_other]:
                    new_dp[new_other] = cost_other
            else:
                cost_other = dist + abs(a - other) + curr_dist
                new_other = prev_b
                if new_other not in new_dp or cost_other < new_dp[new_other]:
                    new_dp[new_other] = cost_other

        dp = new_dp
        prev_b = b

    return min(dp.values())

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for _ in range(t):
        first_multiple_input = input().rstrip().split()
        m = int(first_multiple_input[0])
        n = int(first_multiple_input[1])

        queries = []

        for _ in range(n):
            queries.append(list(map(int, input().rstrip().split())))

        result = twoRobots(m, queries)

        fptr.write(str(result) + '\n')

    fptr.close()
