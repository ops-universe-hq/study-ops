#!/bin/python3

import os
import sys

def solve(arr):
    pop = list(map(int, input().rstrip().split()))
    MOD = 1000000007

    n = len(arr)

    unique_x = sorted(list(set(arr)))
    x_to_idx = {val: i + 1 for i, val in enumerate(unique_x)}
    m = len(unique_x)

    bit_count = [0] * (m + 1)
    bit_sum = [0] * (m + 1)

    def add(idx, val):
        c_idx = idx
        while c_idx <= m:
            bit_count[c_idx] += 1
            bit_sum[c_idx] += val
            c_idx += c_idx & (-c_idx)

    def query(idx):
        c_idx = idx
        cnt = 0
        s = 0
        while c_idx > 0:
            cnt += bit_count[c_idx]
            s += bit_sum[c_idx]
            c_idx -= c_idx & (-c_idx)
        return cnt, s

    total_cable = 0

    cities = sorted(zip(pop, arr))

    current_processed_count = 0
    current_processed_sum = 0

    for pi, xi in cities:
        xi_idx = x_to_idx[xi]

        cnt_le, sum_le = query(xi_idx)
        cnt_gt = current_processed_count - cnt_le
        sum_gt = current_processed_sum - sum_le

        dist_le = xi * cnt_le - sum_le
        dist_gt = sum_gt - xi * cnt_gt

        total_dist = dist_le + dist_gt
        total_cable = (total_cable + pi * total_dist) % MOD

        add(xi_idx, xi)
        current_processed_count += 1
        current_processed_sum += xi

    return total_cable

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        arr_count = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = solve(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
