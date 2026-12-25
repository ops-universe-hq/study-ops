#!/bin/python3

import math
import os
import random
import re
import sys

def blacklist(amounts):
    k = len(amounts)
    n = len(amounts[0])

    # We want to cover all gangsters from 0 to n-1 using a set of non-overlapping
    # intervals (or maybe overlapping if we consider any subset of mercenaries,
    # but usually standard set cover / interval DP).
    # Wait, the problem says: "they have to be assigned in such a way that they
    # eliminate a consecutive group of gangsters in the list... minimize expenses."
    # Can we pick any subset of mercenaries such that their assigned intervals
    # cover all gangsters [0, n-1]? Or is it a partition?
    # Usually, each mercenary offers to kill *all* gangsters in some range [i, j].
    # But wait, amounts is K x N. amounts[m][g] is the cost for mercenary m to kill gangster g?
    # Ah. "All mercenaries charge a different amount to kill different people."
    # Wait, amounts[m] is a list of length N, where amounts[m][g] is the cost for mercenary m to kill gangster g?
    # Or does amounts[m] represent something else?
    # Let's check typical HackerRank "The Blacklist" problem definition:
    # There are K mercenaries. Each mercenary m can eliminate any consecutive range [i, j].
    # But wait, the input format: amounts is K x N.
    # Actually, amounts[m][g] is the cost for mercenary m to kill gangster g.
    # Wait, if a mercenary eliminates a consecutive group [i, j], their cost is the sum of costs for those gangsters, or is it given?
    # Let's re-read: "All mercenaries charge a different amount to kill different people."
    # If mercenary m kills gangsters from i to j, their price is sum(amounts[m][g] for g from i to j).
    # We need to choose a set of mercenaries and for each chosen mercenary, a range [i, j]
    # such that every gangster is covered (usually exactly once, i.e., partition of 1..N).

    # Let's verify dimensions: amounts has K rows and N columns.
    # K mercenaries, N gangsters.

    # DP state:
    # We want to cover gangsters 0 to x.
    # Let dp[mask] be the minimum cost to cover the subset of gangsters represented by mask?
    # But N can be up to what? If N is small (e.g., N <= 20), bitmask DP.
    # Wait, gangsters form a *consecutive* group for each mercenary, but the union of intervals
    # can cover all gangsters. If intervals must be disjoint and partition the set 1..N:
    # Since they cover a *consecutive* group, any valid coverage of 1..N by intervals [i_m, j_m]
    # that partition 1..N means we are partitioning 1..N into contiguous intervals, and assigning
    # each interval to some mercenary.
    # If N is up to 20, we can use interval DP or bitmask DP.
    # Let's check standard constraints for "The Blacklist": N <= 20, K <= 20.
    # If N <= 20, we can use subset DP (bitmask over gangsters) because gangsters must be covered.
    # But wait, each mercenary can kill a *consecutive* group.
    # If we consider partitioning the set of gangsters into contiguous intervals:
    # For a fixed interval [l, r], which single mercenary should we choose to do it?
    # The best mercenary for interval [l, r] is min_{m} sum_{g=l}^{r} amounts[m][g].
    # Let cost(m, l, r) be sum from g=l to r of amounts[m][g].
    # Let best_cost(l, r) = min_{m} cost(m, l, r).
    # Then the problem reduces to partitioning [0, N-1] into contiguous intervals [l_1, r_1], [l_2, r_2], ...
    # to minimize the sum of best_cost(l_p, r_p).
    # Wait! Can multiple mercenaries cover overlapping ranges, or must they partition?
    # "eliminate a consecutive group of gangsters in the list ... gangster i ... gangster j"
    # Usually, to kill *all* of them with minimum cost, and since we want to kill all of them,
    # if intervals overlap, we might pay more, but since costs are non-negative, a partition
    # is optimal if we just need to cover all of them. Wait, can a gangster be killed twice?
    # Even if allowed, non-negative costs mean partition is always optimal or equal to best.
    # But wait, does a mercenary charge for the *whole* interval? Yes.
    # Can we use the same mercenary multiple times for different intervals?
    # "The gangster can use any number of these mercenaries." Yes, a mercenary can be used,
    # but each mercenary can be assigned to *a* consecutive group. Can a mercenary be used multiple times?
    # Usually each mercenary can be used at most once, OR any number of times.
    # If each mercenary can be used at most once, this is weighted set cover or matching,
    # but the intervals partition [0, N-1]. If each mercenary can be used at most once,
    # it's a partition where each interval uses a *distinct* mercenary.
    # Let's check if each mercenary can be used at most once: "K mercenaries are willing to do the job...
    # they have to be assigned in such a way..." This implies each mercenary can be assigned to at most one interval,
    # and we need to choose a subset of mercenaries and assign each to a disjoint interval such that all gangsters are covered.
    # Since every gangster must be covered, and there are K mercenaries, we choose a subset of mercenaries
    # and assign each to a consecutive interval of gangsters, partitioning [0, N-1].

    # Let's implement DP with bitmask of mercenaries and length/end of gangsters, or similar.
    # Since N <= 20 and K <= 20:
    # Bitmask DP over mercenaries:
    # Let dp(mask, i) = min cost to cover gangsters from i to N-1 using the subset of mercenaries represented by mask.
    # But wait, N can be up to what? If N <= 20, 2^N is too large, but 2^K might be feasible if K is small.
    # Usually K <= 20, N <= 20. Wait, if K <= 20 and N <= 20, which one is smaller?
    # Often N is up to 20 and K is up to 20.
    # Let's write a flexible DP or memoized recursion.

    memo = {}

    # Precompute prefix sums for each mercenary to get interval costs quickly.
    # P[m][g] = sum of amounts[m][0...g-1]
    P = []
    for m in range(k):
        row_p = [0] * (n + 1)
        for g in range(n):
            row_p[g+1] = row_p[g] + amounts[m][g]
        P.append(row_p)

    def get_cost(m, l, r):
        return P[m][r+1] - P[m][l]

    # We want to cover gangsters 0..n-1.
    # Let's define solve(mask, start_gangster):
    # mask: bitmask of available mercenaries.
    # start_gangster: the first uncovered gangster.

    def dp(mask, i):
        if i == n:
            return 0
        state = (mask, i)
        if state in memo:
            return memo[state]

        ans = float('inf')
        # Try all available mercenaries in mask
        for m in range(k):
            if not (mask & (1 << m)):
                continue
            # Try all possible end gangsters j from i to n-1
            new_mask = mask ^ (1 << m)
            for j in range(i, n):
                cost = get_cost(m, i, j)
                ans = min(ans, cost + dp(new_mask, j + 1))

        memo[state] = ans
        return ans

    full_mask = (1 << k) - 1
    result = dp(full_mask, 0)
    return result if result != float('inf') else -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    amounts = []

    for _ in range(k):
        amounts.append(list(map(int, input().rstrip().split())))

    result = blacklist(amounts)

    fptr.write(str(result) + '\n')

    fptr.close()
