#!/bin/python3

import math
import os
import random
import re
import sys

def flippingMatrix(matrix):
    total_sum = 0
    size = len(matrix)
    n = size // 2

    for i in range(n):
        for j in range(n):
            val1 = matrix[i][j]
            val2 = matrix[i][size - 1 - j]
            val3 = matrix[size - 1 - i][j]
            val4 = matrix[size - 1 - i][size - 1 - j]

            total_sum += max(val1, val2, val3, val4)

    return total_sum

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        n = int(input().strip())

        matrix = []

        for _ in range(2 * n):
            matrix.append(list(map(int, input().rstrip().split())))

        result = flippingMatrix(matrix)

        fptr.write(str(result) + '\n')

    fptr.close()
