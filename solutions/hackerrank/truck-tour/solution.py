#!/bin/python3

import math
import os
import random
import re
import sys

def truckTour(petrolpumps):
    n = len(petrolpumps)
    start = 0
    tank = 0
    deficit = 0

    for i in range(n):
        tank += petrolpumps[i][0] - petrolpumps[i][1]
        if tank < 0:
            deficit += tank
            start = i + 1
            tank = 0

    if tank + deficit >= 0:
        return start
    else:
        return -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    petrolpumps = []

    for _ in range(n):
        petrolpumps.append(list(map(int, input().rstrip().split())))

    result = truckTour(petrolpumps)

    fptr.write(str(result) + '\n')

    fptr.close()
