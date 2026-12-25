#!/bin/python3

import math
import os
import random
import re
import sys

def cipher(k, s):
    n = len(s) - k + 1
    decoded = []
    current_xor = 0

    for i in range(n):
        if i >= k:
            current_xor ^= int(decoded[i - k])

        bit = int(s[i]) ^ current_xor
        decoded.append(str(bit))
        current_xor ^= bit

    return "".join(decoded)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    s = input()

    result = cipher(k, s)

    fptr.write(result + '\n')

    fptr.close()
