#!/bin/python3

import math
import os
import random
import re
import sys

def coveringStains(k, coordinates):
    MOD = 1000000007
    n = len(coordinates)

    # We need to find the number of ways to remove k points such that
    # the bounding box area of the remaining n-k points is strictly less than X.
    # X is the area of the bounding box of all n points.

    # The bounding box of all points is determined by:
    # min_x, max_x, min_y, max_y
    # Area X = (max_x - min_x) * (max_y - min_y)

    xs = [p[0] for p in coordinates]
    ys = [p[1] for p in coordinates]

    min_x = min(xs)
    max_x = max(xs)
    min_y = min(ys)
    max_y = max(ys)

    X = (max_x - min_x) * (max_y - min_y)

    # Points that define the extremes of the bounding box
    extreme_x_min = [p for p in coordinates if p[0] == min_x]
    extreme_x_max = [p for p in coordinates if p[0] == max_x]
    extreme_y_min = [p for p in coordinates if p[1] == min_y]
    extreme_y_max = [p for p in coordinates if p[1] == max_y]

    # To reduce the area strictly below X, we MUST remove at least one point
    # from EACH of the 4 boundaries (left: min_x, right: max_x, bottom: min_y, top: max_y)
    # Wait, not necessarily 4, but the new bounding box must have a smaller width or smaller height.
    # Actually, Area < X means either new_width < width or new_height < height (or both).
    # Since we can only remove points, to decrease max_x - min_x, we must remove all points at min_x OR all points at max_x.
    # To decrease max_y - min_y, we must remove all points at min_y OR all points at max_y.
    # So a reduction in area requires:
    # (removing all min_x OR all max_x) OR (removing all min_y OR all max_y).
    # Wait, can we reduce both? Yes.
    # Let's use inclusion-exclusion over the extreme sets.

    # The sets of points defining the boundaries:
    # L = points with x == min_x
    # R = points with x == max_x
    # B = points with y == min_y
    # T = points with y == max_y

    L = set(tuple(p) for p in extreme_x_min)
    R = set(tuple(p) for p in extreme_x_max)
    B = set(tuple(p) for p in extreme_y_min)
    T = set(tuple(p) for p in extreme_y_max)

    all_points = set(tuple(p) for p in coordinates)

    # We want to find the number of subsets of size k to REMOVE,
    # such that the remaining n-k points have area < X.
    # Remaining area < X <=> (Removed all of L) OR (Removed all of R) OR (Removed all of B) OR (Removed all of T).

    # Let S1 be the property: Removed all of L.
    # Let S2 be the property: Removed all of R.
    # Let S3 be the property: Removed all of B.
    # Let S4 be the property: Removed all of T.

    # We need the size of the union of subsets of size k that satisfy at least one of these 4 conditions.
    # Since k is small (up to 4 in typical problems of this type, but let's check constraints or use general inclusion-exclusion / combinatorial counting).
    # Wait, k is given as an input, but what is the maximum value of k?
    # Usually k <= 4. If k can be up to n, we need a general method. But here k is up to 4 or so.
    # Let's write a general inclusion-exclusion or simple backtracking/combinatorial function if k <= 4.
    # Wait, if k is up to 4, we can use inclusion-exclusion on the 4 boundary conditions.

    # Let's define sets of boundary conditions:
    # A set of removed points R_set has property L if L <= R_set.
    # Number of ways to choose k points containing a fixed subset of size m is C(n - m, k - m).

    def ways_containing(subset):
        if len(subset) > k:
            return 0
        return math.comb(n - len(subset), k - len(subset))

    # We want to find |{R_set : L <= R_set OR R <= R_set OR B <= R_set OR T <= R_set}| where |R_set| = k.

    # Using Principle of Inclusion-Exclusion (PIE):
    # |U| = sum(C) - sum(C_i intersect C_j) + ...

    # Subsets to consider for union:
    # Since L, R, B, T can intersect (e.g., corners), we should take union of these sets.

    conditions = [L, R, B, T]

    ans = 0
    from itertools import combinations

    # PIE over the 4 conditions
    for i in range(1, 5):
        for combo in combinations(range(4), i):
            # Intersection of condition sets
            union_set = set()
            possible = True
            for idx in combo:
                union_set |= conditions[idx]

            if len(union_set) > k:
                ways = 0
            else:
                ways = math.comb(n - len(union_set), k - len(union_set))

            if i % 2 == 1:
                ans += ways
            else:
                ans -= ways

    return ans % MOD

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    coordinates = []

    for _ in range(n):
        coordinates.append(list(map(int, input().rstrip().split())))

    result = coveringStains(k, coordinates)

    fptr.write(str(result) + '\n')

    fptr.close()
