import math
import os
import random
import re
import sys

def twoStacks(maxSum, a, b):
    sum_b = 0
    count_b = 0

    # Take as many elements from b as possible without exceeding maxSum
    while count_b < len(b) and sum_b + b[count_b] <= maxSum:
        sum_b += b[count_b]
        count_b += 1

    max_score = count_b
    sum_a = 0

    # Try adding elements from a one by one
    for count_a in range(1, len(a) + 1):
        sum_a += a[count_a - 1]

        # If sum exceeds maxSum, remove elements from b until it doesn't
        while sum_a + sum_b > maxSum and count_b > 0:
            count_b -= 1
            sum_b -= b[count_b]

        if sum_a + sum_b > maxSum:
            break

        max_score = max(max_score, count_a + count_b)

    return max_score

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    g = int(input().strip())

    for g_itr in range(g):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        maxSum = int(first_multiple_input[2])

        a = list(map(int, input().rstrip().split()))

        b = list(map(int, input().rstrip().split()))

        result = twoStacks(maxSum, a, b)

        fptr.write(str(result) + '\n')

    fptr.close()
