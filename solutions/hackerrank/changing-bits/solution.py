#!/bin/python3

import math
import os
import random
import re
import sys

def changeBits(a, b, queries):
    n = len(a)
    val_a = int(a, 2)
    val_b = int(b, 2)

    out = []
    for q in queries:
        parts = q.split()
        cmd = parts[0]
        idx = int(parts[1])
        if cmd == 'set_a':
            x = int(parts[2])
            if x == 1:
                val_a |= (1 << idx)
            else:
                val_a &= ~(1 << idx)
        elif cmd == 'set_b':
            x = int(parts[2])
            if x == 1:
                val_b |= (1 << idx)
            else:
                val_b &= ~(1 << idx)
        elif cmd == 'get_c':
            c = val_a + val_b
            bit = (c >> idx) & 1
            out.append(str(bit))

    print(''.join(out))

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    ab_size = int(first_multiple_input[0])

    queries_size = int(first_multiple_input[1])

    a = input()

    b = input()

    queries = []

    for _ in range(queries_size):
        queries_item = input()
        queries.append(queries_item)

    changeBits(a, b, queries)
