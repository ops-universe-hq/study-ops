#!/bin/python3

import math
import os
import random
import re
import sys

def solve(tree, queries):
    # Sort edges by weight
    edges = sorted(tree, key=lambda x: x[2])
    n = len(tree) + 1

    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    # Collect distinct weights and the number of paths formed at each weight
    # Using Kruskal's structure: when merging two components of size s1 and s2
    # with an edge of weight w, the number of new paths of max weight w
    # is s1 * s2.

    # We can compress identical weights.
    from collections import defaultdict
    weight_paths = defaultdict(int)

    for u, v, w in edges:
        root_u = find(u)
        root_v = find(v)
        if root_u != root_v:
            s1 = size[root_u]
            s2 = size[root_v]
            weight_paths[w] += s1 * s2
            parent[root_v] = root_u
            size[root_u] += s2

    weights = sorted(weight_paths.keys())
    counts = [weight_paths[w] for w in weights]

    # Prefix sums of counts
    pref = [0] * (len(weights) + 1)
    for i in range(len(weights)):
        pref[i+1] = pref[i] + counts[i]

    import bisect

    ans = []
    for L, R in queries:
        # Find paths with cost C in [L, R]
        # Weights < L have max weight < L, so they don't contribute.
        # Weights > R have max weight > R, so they don't contribute.
        # We need sum of counts for weights in [L, R].

        idx_left = bisect.bisect_left(weights, L)
        idx_right = bisect.bisect_right(weights, R)

        total = pref[idx_right] - pref[idx_left]
        ans.append(total)

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    q = int(first_multiple_input[1])

    tree = []

    for _ in range(n - 1):
        tree.append(list(map(int, input().rstrip().split())))

    queries = []

    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = solve(tree, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
