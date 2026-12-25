#!/bin/python3

import math
import os
import random
import re
import sys

def xorAndSum(a, b):
    MOD = 1000000007

    # Pad strings to make lengths consistent and large enough
    # Max length can be around 314159 + 500,000
    MAX_LEN = 500000
    a = a.zfill(MAX_LEN)
    b = b.zfill(MAX_LEN)

    # Reverse so that index 0 corresponds to the least significant bit (2^0)
    a_rev = a[::-1]
    b_rev = b[::-1]

    # Convert to lists of integers for fast manipulation
    A = [int(x) for x in a_rev]
    B = [int(x) for x in b_rev]

    # Prefix sum of B to efficiently count number of 1s in a range
    # P[i] = sum(B[0...i-1])
    P = [0] * (MAX_LEN + 1)
    for i in range(MAX_LEN):
        P[i+1] = P[i] + B[i]

    total_sum = 0

    # We sum up the contribution of each bit position k from 0 to MAX_LEN + 314159
    # For a bit position k, what is the coefficient of 2^k in the total sum?
    # The sum is sum_{i=0}^{314159} (a ^ (b << i))
    # At bit position k:
    # We sum over i from 0 to 314159: (a_k ^ b_{k-i}) * 2^k
    # So the coefficient of 2^k is sum_{i=0}^{314159} (a_k ^ b_{k-i})
    # If a_k == 0, this is sum (b_{k-i}), which is the number of 1s in b at positions k-314159 to k.
    # If a_k == 1, this is sum (1 - b_{k-i}) = (number of terms) - (number of 1s in b in that range).

    # Let's compute prefix sums of B to answer range sum queries of 1s in B.
    # Range of i is [0, 314159], so k-i ranges from [k - 314159, k].

    limit_k = MAX_LEN + 314159

    # To optimize, we can compute the sum efficiently.
    # Notice that B has length MAX_LEN. For indices < 0 or >= MAX_LEN, B is 0.

    # Let's define a helper to get sum of B in range [L, R]
    def get_B_sum(L, R):
        if L > R:
            return 0
        L = max(0, L)
        R = min(MAX_LEN - 1, R)
        if L > R:
            return 0
        return P[R + 1] - P[L]

    num_i = 314159 + 1

    # We can iterate k from 0 to limit_k
    # Actually, A beyond MAX_LEN (original MSBs) are 0.
    # Let's just do it cleanly.

    # To avoid TLE in Python, we can vectorize or use fast loops,
    # but 800,000 iterations with simple arithmetic in Python might need to be fast.
    # Let's optimize the loop.

    ans = 0
    pow2 = 1

    # Precompute powers of 2 modulo MOD
    # Or just maintain pow2 *= 2 % MOD

    # Let's write the loop efficiently
    # Total positions k goes up to MAX_LEN + 314159

    # Optimization:
    # sum_{k=0}^{limit} [ (sum_{i=0}^{314159} (A[k] ^ B[k-i])) * 2^k ] % MOD

    # Let count_1(k) = sum_{i=0}^{314159} B[k-i] = get_B_sum(k - 314159, k)
    # If A[k] == 0: count_diff(k) = count_1(k)
    # If A[k] == 1: count_diff(k) = (314159 + 1) - count_1(k)

    # Let's compute this in a loop. To make it fast in Python, keep it simple.

    current_pow = 1

    # We can extend A and P bounds properly
    # A has size MAX_LEN, indices 0 to MAX_LEN-1. For k >= MAX_LEN, A[k] = 0.

    for k in range(limit_k + 1):
        ak = A[k] if k < MAX_LEN else 0

        # range of k-i is [k - 314159, k]
        L = k - 314159
        R = k
        b_sum = get_B_sum(L, R)

        if ak == 0:
            ones = b_sum
        else:
            ones = num_i - b_sum

        if ones > 0:
            ans = (ans + ones * current_pow) % MOD

        current_pow = (current_pow * 2) % MOD

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    a = input()

    b = input()

    result = xorAndSum(a, b)

    fptr.write(str(result) + '\n')

    fptr.close()
