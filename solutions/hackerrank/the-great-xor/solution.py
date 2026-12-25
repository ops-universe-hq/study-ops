#!/bin/python3

import math
import os
import random
import re
import sys

def theGreatXor(x):
    result = 0
    bit_position = 1
    while x > 0:
        if (x & 1) == 0:
            result += bit_position
        x >>= 1
        bit_position <<= 1
    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        x = int(input().strip())

        result = theGreatXor(x)

        fptr.write(str(result) + '\n')

    fptr.close()
