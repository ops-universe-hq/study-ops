#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'gameOfStones' function below.
#
# The function is expected to return a STRING.
# The function accepts INTEGER n as parameter.
#

def gameOfStones(n):
    # A position is a winning position if there is at least one move
    # to a losing position. It is a losing position if all possible
    # moves lead to winning positions.
    # Allowed moves are -2, -3, -5.

    # 0 stones: no moves possible, current player loses (so state is False)
    # 1 stone: no valid moves (-2, -3, -5 impossible), current player loses (False)
    # 2 stones: can move to 0 (which is False), so 2 is True (First wins)
    # 3 stones: can move to 0, so 3 is True
    # 4 stones: moves to 2, 1. 2 is True, 1 is False. Since it can move to 1 (False), 4 is True.
    # 5 stones: moves to 3, 2, 0. 0 is False, so 5 is True.

    # Notice the pattern for n mod 7:
    # 0 -> Second
    # 1 -> Second
    # 2 -> First
    # 3 -> First
    # 4 -> First
    # 5 -> First
    # 6 -> First

    if n % 7 in [0, 1]:
        return "Second"
    else:
        return "First"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = gameOfStones(n)

        fptr.write(result + '\n')

    fptr.close()
