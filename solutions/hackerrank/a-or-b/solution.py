#!/bin/python3

import math
import os
import random
import re
import sys

def aOrB(k, a_hex, b_hex, c_hex):
    # Convert hex strings to large integers
    A = int(a_hex, 16)
    B = int(b_hex, 16)
    C = int(c_hex, 16)

    # We need to consider up to around 200000 bits, max length of strings is typically 50000 chars -> 200000 bits.
    # Actually, Python handles arbitrarily large integers, so bitwise operations are fast.

    # Let's find the maximum number of bits needed (e.g., max bit length of A, B, C)
    # To be safe, check up to 50000 * 4 = 200000 bits.

    # First pass: check if A | B == C can be satisfied, and calculate min changes.
    # For each bit position i from 0 upwards:
    # Let ca, cb, cc be the i-th bits of A, B, C respectively.

    # To satisfy A' | B' = C':
    # If cc = 0: we must have ca' = 0 and cb' = 0.
    #   Cost: if ca == 1, change to 0 (cost 1). If cb == 1, change to 0 (cost 1).
    # If cc = 1: we must have (ca' = 1 or cb' = 1).
    #   If already ca == 1 or cb == 1, we can keep them (cost 0).
    #   If both ca == 0 and cb == 0, we must change one of them to 1.
    #     To make A' as small as possible later, we prefer to change B' to 1 (cost 1), keeping A' = 0.

    # Let's collect the operations and total cost.

    # We can process bit by bit. Since strings can be long, we can do it mathematically or via binary strings.
    # Let's pad A, B, C to the same length in binary.
    # Max length in bits: 4 * max(len(a_hex), len(b_hex), len(c_hex))

    max_len = max(len(a_hex), len(b_hex), len(c_hex)) * 4

    # We can use bin() or just bitwise shifts.
    # Let's construct A_prime and B_prime as integers.

    A_prime = A
    B_prime = B

    changes = [] # list to store bit positions and choices

    cost = 0
    # We check bits from highest to lowest or lowest to highest? Doesn't matter for cost,
    # but for minimizing A' then B', greedy choices matter.
    # Actually, minimizing A' means we want higher bits of A' to be 0 if possible.
    # So we should process from highest bit down to 0, or just use the standard logic.

    # Let's determine max bits
    bit_length = max(A.bit_length(), B.bit_length(), C.bit_length(), 1)

    # First pass to compute minimum changes needed
    # We will iterate from top bit down to 0
    total_cost = 0

    # Store decisions
    # For each bit i:
    # We need to know what changes are forced.

    # Let's build lists of bits
    # A_bits, B_bits, C_bits

    # To handle arbitrary bit length efficiently:
    needed_changes = 0

    # We can iterate i from bit_length - 1 down to 0
    # Wait, what if C has more bits? bit_length considers C as well.

    # Let's do it using a loop over bit positions from max_len down to 0.
    # max_len can be up to 200,000, Python handles this easily.

    # Let's use bin strings padded with zeros.
    format_len = max(len(a_hex), len(b_hex), len(c_hex)) * 4
    a_bin = bin(A)[2:].zfill(format_len)
    b_bin = bin(B)[2:].zfill(format_len)
    c_bin = bin(C)[2:].zfill(format_len)

    a_prime_list = list(a_bin)
    b_prime_list = list(b_bin)
    c_list = list(c_bin)

    n = len(c_list)

    for i in range(n):
        ca = int(a_prime_list[i])
        cb = int(b_prime_list[i])
        cc = int(c_list[i])

        if cc == 0:
            if ca == 1:
                total_cost += 1
            if cb == 1:
                total_cost += 1
        else: # cc == 1
            if ca == 0 and cb == 0:
                total_cost += 1

    if total_cost > k:
        print("-1")
        return

    # Second pass: if we have extra budget (k - total_cost > 0), we can optimize:
    # To make A' as small as possible, we want to change 1s in A' to 0s if possible.
    # When can we change a 1 in A' to 0?
    # If ca == 1 and cc == 1:
    #   If we change ca to 0, we must ensure cb is 1 so that cb' | ca' = cc still holds.
    #   If cb is already 1, we can change ca from 1 to 0 for a cost of 1. (Saves A', costs 1 change).
    #   If cb is 0, we can change ca to 0 AND cb to 1, but that costs 2 changes (one to turn ca off, one to turn cb on). Net change in cost: 0.
    #   Wait, if cb is 0 and we want ca=0, cb=1, the cost is already accounted for (we needed one of them to be 1, which was cb, so cb was already turned to 1 or was 1).

    # Let's do this greedily from most significant bit to least significant bit:
    # Goal 1: Minimize A' (make as many 1s in A' into 0s as possible).
    # Goal 2: Minimize B' (make as many 1s in B' into 0s as possible).

    remaining_k = k - total_cost

    # First, enforce basic correctness (Pass 1 execution)
    for i in range(n):
        ca = int(a_prime_list[i])
        cb = int(b_prime_list[i])
        cc = int(c_list[i])

        if cc == 0:
            if ca == 1:
                a_prime_list[i] = '0'
            if cb == 1:
                b_prime_list[i] = '0'
        else:
            if ca == 0 and cb == 0:
                # prefer setting B to 1 to keep A small
                b_prime_list[i] = '1'

    # Now optimize from left to right (MSB to LSB) to minimize A'
    for i in range(n):
        if remaining_k <= 0:
            break
        ca = int(a_prime_list[i])
        cb = int(b_prime_list[i])
        cc = int(c_list[i])

        if ca == 1:
            # Can we turn off ca?
            # If cb == 1, we can turn ca off with cost 1.
            if cb == 1:
                if remaining_k >= 1:
                    a_prime_list[i] = '0'
                    remaining_k -= 1
            else:
                # cb == 0, but cc == 1. If we turn ca off, we MUST turn cb on.
                # Cost to turn ca 1->0 (cost 1) and cb 0->1 (cost 1). Total cost = 2.
                if remaining_k >= 2:
                    a_prime_list[i] = '0'
                    b_prime_list[i] = '1'
                    remaining_k -= 2

    # Now optimize to minimize B'
    for i in range(n):
        if remaining_k <= 0:
            break
        ca = int(a_prime_list[i])
        cb = int(b_prime_list[i])
        cc = int(c_list[i])

        if cb == 1:
            # Can we turn off cb?
            # We can turn cb off only if ca == 1 (since cc == 1 and ca | cb = cc).
            # If ca == 1, turning cb off costs 1.
            if ca == 1:
                if remaining_k >= 1:
                    b_prime_list[i] = '0'
                    remaining_k -= 1

    A_res = int("".join(a_prime_list), 2)
    B_res = int("".join(b_prime_list), 2)

    print(hex(A_res)[2:].upper())
    print(hex(B_res)[2:].upper())

if __name__ == '__main__':
    q = int(input().strip())

    for q_itr in range(q):
        k = int(input().strip())

        a = input()

        b = input()

        c = input()

        aOrB(k, a, b, c)
