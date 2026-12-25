#!/bin/python3

import math
import os
import random
import re
import sys

def getMax(operations):
    stack = []
    max_stack = []
    res = []

    for op in operations:
        if op[0] == '1':
            _, val_str = op.split()
            val = int(val_str)
            stack.append(val)
            if not max_stack or val >= max_stack[-1]:
                max_stack.append(val)
            else:
                max_stack.append(max_stack[-1])
        elif op == '2':
            if stack:
                stack.pop()
                max_stack.pop()
        elif op == '3':
            if max_stack:
                res.append(max_stack[-1])

    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    ops = []

    for _ in range(n):
        ops_item = input()
        ops.append(ops_item)

    res = getMax(ops)

    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')

    fptr.close()
