#!/bin/python3

import math
import os
import random
import re
import sys
from functools import reduce
import operator

#
# Complete the 'nimGame' function below.
#
# The function is expected to return a STRING.
# The function accepts INTEGER_ARRAY pile as parameter.
#

def nimGame(pile):
    # In the game of Nim, the first player wins if and only if
    # the XOR sum of the sizes of all piles is not equal to 0.
    xor_sum = reduce(operator.xor, pile)
    if xor_sum != 0:
        return "First"
    else:
        return "Second"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    g = int(input().strip())

    for g_itr in range(g):
        n = int(input().strip())

        pile = list(map(int, input().rstrip().split()))

        result = nimGame(pile)

        fptr.write(result + '\n')

    fptr.close()
