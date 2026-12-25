#!/bin/python3

import math
import os
import random
import re
import sys

def stoneDivision(n, s):
    memo = {}

    def solve(y):
        if y in memo:
            return memo[y]

        max_moves = 0
        for x in s:
            if x != y and y % x == 0:
                # We split y into y/x piles of size x.
                # Each of these piles can be further divided.
                # Number of moves to divide one pile of size x is solve(x).
                # Total moves for this choice: (y/x) * solve(x) + (y/x)
                # Wait, splitting y into y/x piles of size x takes 1 move for the initial split,
                # plus the moves obtained from further dividing each of the y/x piles of size x.
                # So: 1 + (y / x) * solve(x).

                sub_moves = 1 + (y // x) * solve(x)
                if sub_moves > max_moves:
                    max_moves = sub_moves

        memo[y] = max_moves
        return max_moves

    return solve(n)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        s = list(map(int, input().rstrip().split()))

        result = stoneDivision(n, s)

        fptr.write(str(result) + '\n')

    fptr.close()
