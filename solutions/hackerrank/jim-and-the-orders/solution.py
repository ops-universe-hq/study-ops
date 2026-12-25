#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'jimOrders' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts 2D_INTEGER_ARRAY orders as parameter.
#

def jimOrders(orders):
    serve_times = []
    for i in range(len(orders)):
        customer_id = i + 1
        serve_time = orders[i][0] + orders[i][1]
        serve_times.append((serve_time, customer_id))

    serve_times.sort(key=lambda x: (x[0], x[1]))

    return [customer_id for serve_time, customer_id in serve_times]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    orders = []

    for _ in range(n):
        orders.append(list(map(int, input().rstrip().split())))

    result = jimOrders(orders)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
