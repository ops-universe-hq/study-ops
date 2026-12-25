#!/bin/python3

import math
import os
import random
import re
import sys

def chessboardGame(x, y):
    if (x % 4 == 0 or x % 4 == 3) or (y % 4 == 0 or y % 4 == 3):
        return "First"
    else:
        return "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        x = int(first_multiple_input[0])

        y = int(first_multiple_input[1])

        result = chessboardGame(x, y)

        fptr.write(result + '\n')

    fptr.close()
