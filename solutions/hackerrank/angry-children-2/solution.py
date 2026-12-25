#!/bin/python3

import math
import os
import random
import re
import sys

def angryChildren(k, packets):
    packets.sort()

    # Calculate initial unfairness for the first window of size k
    current_unfairness = 0
    prefix_sum = 0
    for i in range(k):
        current_unfairness += i * packets[i] - prefix_sum
        prefix_sum += packets[i]

    min_unfairness = current_unfairness

    # Slide the window across the sorted array
    for i in range(k, len(packets)):
        # Remove packets[i-k] and add packets[i]
        # The formula for sliding window sum of absolute differences:
        # New unfairness = old_unfairness - 2 * sum_{j=0}^{k-2} P[i-k+1 + j] + (k-1)*P[i-k] + (k-1)*P[i]
        # More precisely, using prefix sums:
        # sum of (j * P[i-k+1+j]) for j from 0 to k-1
        # Let's use the efficient O(1) transition formula:
        # U_{new} = U_{old} - 2 * sum(packets[i-k+1 ... i-1]) + (k-1) * packets[i-k] + (k-1) * packets[i]
        # Wait, the exact relation is:
        # U_new = U_old - 2 * (sum of elements in window except last) + (k-1)*packets[i-k] + (k-1)*packets[i]
        # Let's derive it properly:
        # U = sum_{0 <= p < q < k} (packets[start + q] - packets[start + p])
        # When start increments by 1:
        # We lose terms involving packets[start] and gain terms involving packets[end]
        pass

    # Re-evaluating with standard O(1) sliding window update:
    # Let S be the sum of elements in the current window of size k.
    # U_{new} = U_{old} - 2 * (sum of all elements in old window except the first) + (k-1)*packets[i-k] + (k-1)*packets[i] ... wait, let's use prefix sums.

    # Let's rewrite using the standard O(N log N) solution:
    # U = sum_{j=0}^{k-1} j * packets[i+j] - sum_{j=0}^{k-1} prefix_sum...
    # Actually, U = sum_{j=0}^{k-1} (2j - k + 1) * packets[i+j] is incorrect.
    # Correct formula for unfairness of sorted window A[0...k-1]:
    # U = sum_{i=0}^{k-1} (i * A[i] - prefix_sum(i))
    # When window slides from A[0...k-1] to A[1...k]:
    # U_new = U_old - 2 * sum(A[1...k-1]) + (k-1)*A[0] + (k-1)*A[k] ... wait.

    # Let's compute prefix sums for O(1) window sum.
    # sum(A[1...k-1]) = S_old - A[0]
    # Sum of A[1...k] = S_old - A[0] + A[k]

    S = sum(packets[:k])
    current_unfairness = 0
    pref = 0
    for i in range(k):
        current_unfairness += i * packets[i] - pref
        pref += packets[i]

    min_unfairness = current_unfairness

    # To slide efficiently:
    # The sum of elements in the window excluding the first and including the new one can be tracked.
    # Let's maintain window sum S = sum(packets[i-k+1 ... i])
    # Sum of elements from i-k+1 to i-1 is S - packets[i]
    # Actually, let's use the exact O(N log N) formula with prefix sums of packets.

    n = len(packets)
    pref_packets = [0] * (n + 1)
    for i in range(n):
        pref_packets[i+1] = pref_packets[i] + packets[i]

    # U(i) = sum_{j=0}^{k-1} packets[i+j] * j - sum_{j=0}^{k-1} packets[i+j] * (k - 1 - j) ? No.
    # Unfairness of window starting at index i:
    # U = sum_{j=0}^{k-1} packets[i+j] * (2*j - k + 1)
    # Let's check for k=3, packets = [3, 3, 4]
    # j=0: 3 * (0 - 2) = -6
    # j=1: 3 * (2 - 2) = 0
    # j=2: 4 * (4 - 2) = 8
    # Total = 2. Matches!

    # Formula: U(i) = sum_{j=0}^{k-1} packets[i+j] * (2*j - k + 1)
    # Wait! Does this linear combination work?
    # Let's check k=3, indices 0, 1, 2:
    # 2*0 - 2 = -2
    # 2*1 - 2 = 0
    # 2*2 - 2 = 2
    # So U = -packets[i] + 0 * packets[i+1] + packets[i+2] * ? No, weights are -2, 0, 2.
    # Wait, for k=3, weights are -2, 0, 2?
    # Let's check: packets[0]*(-2) + packets[1]*(0) + packets[2]*(2) = -3(2) + 4(2) = 2. Yes!
    # In general, weight for index j in window (0 to k-1) is 2*j - k + 1.
    # Let's verify for k=4: weights should be -3, -1, 1, 3 (since 2*j - 4 + 1 = 2j - 3).
    # j=0: -3, j=1: -1, j=2: 1, j=3: 3.
    # Sum of (A[q] - A[p]) for all p < q:
    # For A[0]: subtracted 3 times (-3)
    # For A[1]: subtracted 1, added 1 -> net -1
    # For A[2]: subtracted 1, added 1 -> net 1
    # For A[3]: added 3 times (3)
    # Wow, U = sum_{j=0}^{k-1} packets[i+j] * (2*j - k + 1) is identically correct for any sorted window!

    # Let's double check for k=3: weights (-2, 0, 2).
    # Packets [3, 3, 4]: 3*(-2) + 3*0 + 4*2 = -6 + 8 = 2. Correct!

    # So U(i) = sum_{j=0}^{k-1} packets[i+j] * (2*j - k + 1).
    # Can we compute U(i+1) from U(i) in O(1)?
    # U(i) = sum_{j=0}^{k-1} P[i+j] (2j - k + 1)
    # U(i+1) = sum_{j=0}^{k-1} P[i+1+j] (2j - k + 1)
    # Let's express U(i+1) - U(i):
    # This is a standard sliding dot product, which can be updated in O(1) using prefix sums of (P[m] * m) and P[m].

    # Even simpler:
    # U(i) = 2 * sum_{j=0}^{k-1} j * P[i+j] - (k - 1) * sum_{j=0}^{k-1} P[i+j]
    # Let S1(i) = sum_{j=0}^{k-1} P[i+j] (standard range sum)
    # Let S2(i) = sum_{j=0}^{k-1} j * P[i+j]
    # Notice that S2(i+1) = sum_{j=0}^{k-1} j * P[i+1+j] = sum_{m=1}^{k} (m-1) * P[i+m]
    # = sum_{m=1}^{k} m * P[i+m] - sum_{m=1}^{k} P[i+m]
    # = S2(i) + (k) * P[i+k] - 0 * P[i] - (S1(i) - P[i] + P[i+k]) ... let's be precise.

    # Let's just use the O(N log N) approach with the initial full calculation and sliding window via prefix sums of weighted arrays, or just use the direct O(N log N) since N is up to 10^5 and time limit is generous. Wait, N can be up to 10^5, so O(N) sliding window is required.

    # Let's implement the O(N) sliding window using S1 and S2:
    # S1(i) is sum of window i. S1(i+1) = S1(i) - P[i] + P[i+k]
    # S2(i) = sum_{j=0}^{k-1} j * P[i+j]
    # S2(i+1) = sum_{j=0}^{k-1} j * P[i+1+j] = P[i+1]*0 + P[i+2]*1 + ... + P[i+k]*(k-1)
    # = (P[i+1]*1 + P[i+2]*2 + ... + P[i+k-1]*(k-1) + P[i+k]*k) - (P[i+1] + P[i+2] + ... + P[i+k])
    # = (S2(i) - 0*P[i] + k*P[i+k]) - (S1(i) - P[i] + P[i+k])? No.
    # Let's expand S2(i+1):
    # S2(i+1) = sum_{j=0}^{k-1} j * P[i+1+j]
    # Let m = j + 1. As j goes from 0 to k-1, m goes from 1 to k.
    # S2(i+1) = sum_{m=1}^{k} (m - 1) * P[i+m]
    # = sum_{m=1}^{k} m * P[i+m] - sum_{m=1}^{k} P[i+m]
    # Note that sum_{m=1}^{k} P[i+m] = S1(i) - P[i] + P[i+k]
    # And sum_{m=1}^{k} m * P[i+m] = sum_{j=0}^{k-1} (j+1) * P[i+1+j] ... wait.
    # Let's shift index: sum_{m=1}^{k} m * P[i+m] = sum_{j=0}^{k-1} (j+1) * P[i+1+j]
    # = sum_{j=0}^{k-1} j * P[i+1+j] + sum_{j=0}^{k-1} P[i+1+j]
    # = S2(i+1) + (S1(i) - P[i] + P[i+k])
    # This doesn't directly give S2(i+1) from S2(i).

    # Let's relate sum_{m=1}^{k} m * P[i+m] to S2(i):
    # S2(i) = sum_{j=0}^{k-1} j * P[i+j] = 0*P[i] + 1*P[i+1] + ... + (k-1)*P[i+k-1]
    # sum_{m=1}^{k} m * P[i+m] = 1*P[i+1] + 2*P[i+2] + ... + k*P[i+k]
    # Notice this is equal to S2(i) - 0*P[i] + k*P[i+k] ? No!
    # In S2(i), the coefficients are 0, 1, ..., k-1 for P[i], P[i+1], ..., P[i+k-1].
    # In sum_{m=1}^{k} m * P[i+m], the coefficients are 1, 2, ..., k for P[i+1], ..., P[i+k].
    # Let's write it out:
    # sum_{m=1}^{k} m * P[i+m] = sum_{j=0}^{k-1} (j+1) * P[i+1+j]
    # = sum_{j=0}^{k-1} j * P[i+1+j] + sum_{j=0}^{k-1} P[i+1+j]
    # = S2(i+1) + S1(i+1)
    # On the other hand, we can also express sum_{m=1}^{k} m * P[i+m] starting from S2(i):
    # sum_{m=1}^{k} m * P[i+m] = 1*P[i+1] + 2*P[i+2] + ... + (k-1)*P[i+k-1] + k*P[i+k]
    # = (0*P[i] + 1*P[i+1] + ... + (k-1)*P[i+k-1]) - 0*P[i] + (0*P[i+1] + ... + P[i+k-1]) + k*P[i+k] - sum_{j=1}^{k-1} P[i+j] ?
    # Let's use the known O(N) sliding window formula for unfairness:
    # U(i+1) = U(i) - 2 * sum_{j=1}^{k-1} P[i+j] + (k-1) * P[i] + (k-1) * P[i+k]
    # Wait! Let's check this formula:
    # U_new = U_old - 2 * (S1(i) - P[i]) + (k-1)*P[i] + (k-1)*P[i+k]
    # Let's test for our example: n=7, k=3, packets = [3, 3, 4, 5, 7, 9, 10]
    # Window 0: [3, 3, 4], U = 2. S1 = 10.
    # Window 1: [3, 4, 5], expected U:
    # Pairs for [3, 4, 5]: (3,4)->1, (3,5)->2, (4,5)->1 => Total = 4.
    # Let's apply formula:
    # U_new = 2 - 2 * (10 - 3) + (2)*3 + (2)*5
    # = 2 - 2 * 7 + 6 + 10 = 2 - 14 + 6 + 10 = 4. Exactly 4!

    # Wow, the formula is:
    # U(i+1) = U(i) - 2 * (S1(i) - packets[i]) + (k - 1) * packets[i] + (k - 1) * packets[i + k]
    # And S1(i+1) = S1(i) - packets[i] + packets[i+k]

    # This is O(1) per step!

    S1 = sum(packets[:k])
    current_unfairness = 0
    pref = 0
    for j in range(k):
        current_unfairness += j * packets[j] - pref
        pref += packets[j]

    min_unfairness = current_unfairness

    for i in range(len(packets) - k):
        current_unfairness = current_unfairness - 2 * (S1 - packets[i]) + (k - 1) * packets[i] + (k - 1) * packets[i + k]
        S1 = S1 - packets[i] + packets[i + k]
        if current_unfairness < min_unfairness:
            min_unfairness = current_unfairness

    return min_unfairness

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    k = int(input().strip())

    packets = []

    for _ in range(n):
        packets_item = int(input().strip())
        packets.append(packets_item)

    result = angryChildren(k, packets)

    fptr.write(str(result) + '\n')

    fptr.close()
