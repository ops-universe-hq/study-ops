#!/bin/python3

import math
import os
import random
import re
import sys
import heapq

def minimumAverage(customers):
    customers.sort(key=lambda x: x[0])

    n = len(customers)
    current_time = 0
    total_wait_time = 0
    i = 0
    min_heap = []

    while i < n or min_heap:
        while i < n and customers[i][0] <= current_time:
            heapq.heappush(min_heap, (customers[i][1], customers[i][0]))
            i += 1

        if min_heap:
            duration, arrival = heapq.heappop(min_heap)
            current_time += duration
            total_wait_time += current_time - arrival
        else:
            current_time = customers[i][0]

    return total_wait_time // n

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    customers = []

    for _ in range(n):
        customers.append(list(map(int, input().rstrip().split())))

    result = minimumAverage(customers)

    fptr.write(str(result) + '\n')

    fptr.close()
