#!/bin/python3

import math
import os
import random
import re
import sys

class FenwickTree:
    def __init__(self, size):
        self.tree = [0] * (size + 1)
        self.size = size

    def update(self, idx, val):
        while idx <= self.size:
            if val > self.tree[idx]:
                self.tree[idx] = val
            idx += idx & (-idx)

    def query(self, idx):
        res = 0
        while idx > 0:
            if self.tree[idx] > res:
                res = self.tree[idx]
            idx -= idx & (-idx)
        return res

def solve(a, w):
    sorted_a = sorted(list(set(a)))
    val_to_rank = {val: i + 1 for i, val in enumerate(sorted_a)}

    ft = FenwickTree(len(sorted_a))

    max_weight = 0
    for x, weight in zip(a, w):
        rank = val_to_rank[x]
        prev_max = ft.query(rank - 1)
        curr_weight = prev_max + weight
        ft.update(rank, curr_weight)
        if curr_weight > max_weight:
            max_weight = curr_weight

    return max_weight

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        a = list(map(int, input().rstrip().split()))

        w = list(map(int, input().rstrip().split()))

        result = solve(a, w)

        fptr.write(str(result) + '\n')

    fptr.close()
