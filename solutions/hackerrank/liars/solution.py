#!/bin/python3

import math
import os
import random
import re
import sys

def liars(n, sets):
    dp_min = [0] + [float('inf')] * n
    dp_max = [0] + [-float('inf')] * n

    for i in range(1, n + 1):
        next_min = [float('inf')] * (n + 1)
        next_max = [-float('inf')] * (n + 1)
        for s in range(n + 1):
            if dp_min[s] != float('inf'):
                # Soldier i is truthful (0 liars added)
                next_min[s] = min(next_min[s], dp_min[s])
                next_max[s] = max(next_max[s], dp_max[s])
            if s > 0 and dp_min[s-1] != float('inf'):
                # Soldier i is a liar (1 liar added)
                next_min[s] = min(next_min[s], dp_min[s-1] + 1)
                next_max[s] = max(next_max[s], dp_max[s-1] + 1)
        dp_min, dp_max = next_min, next_max

        # Filter by constraints that end at i
        for a, b, c in sets:
            if b == i:
                for s in range(n + 1):
                    # The number of liars in a..b is s_b - s_{a-1}
                    # We need to check if there exists a valid s_{a-1} such that s - s_{a-1} == c
                    # i.e., s_{a-1} = s - c
                    pass

        # Actually, let's properly filter the DP states at each step `i`
        # Instead of full DP filtering per step, we can just enforce constraints for all b == i.
        # But wait, standard DP state is just dp[s] = min/max liars up to soldier i with total s liars.
        # A range constraint [a, b] with C liars means: prefix[b] - prefix[a-1] == C.
        # If we store the min and max possible prefix sums, or just filter states:

    # Let's rewrite using a simpler logic: since N <= 101, we can use a simpler constraint satisfaction or just fix the DP state.
    # Actually, a better DP state: dp[i][s] = min/max validation, but we can also just use the constraints directly.

    # Let's use standard meet-in-the-middle or constraint propagation with Bellman-Ford, but fixed.
    # The previous Bellman-Ford had issue with edge definitions or negative cycles if not careful.
    # Let's implement a reliable BFS / DP over possible prefix sum arrays, or use ILP/network flow.
    # Since N <= 101, we can use simple meet-in-the-middle or just check all possible values of L from 0 to N,
    # and for a fixed L, check if there exists an assignment.
    # Wait, for a fixed L, finding if it's possible can be done with difference constraints (Bellman-Ford / SPFA).
    # Since N <= 101, N is very small! We can just check each L from 0 to N.

    possible_L = []
    for L in range(n + 1):
        # Check if total liars = L is possible using difference constraints
        # S_n - S_0 = L
        edges = []
        for i in range(1, n + 1):
            edges.append((i, i-1, 0))   # S_{i-1} - S_i <= 0 => S_i >= S_{i-1}
            edges.append((i-1, i, 1))   # S_i - S_{i-1} <= 1 => S_i <= S_{i-1} + 1
        for a, b, c in sets:
            edges.append((a-1, b, c))   # S_b - S_{a-1} <= c
            edges.append((b, a-1, -c))  # S_{a-1} - S_b <= -c

        # Add S_n - S_0 = L  =>  S_n - S_0 <= L and S_0 - S_n <= -L
        edges.append((0, n, L))
        edges.append((n, 0, -L))

        # Run Bellman-Ford to check for negative cycles
        dist = [0] * (n + 1)
        has_negative_cycle = False
        for _ in range(n + 1):
            updated = False
            for u, v, w in edges:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    updated = True
            if not updated:
                break
        else:
            # If we completed the loop and still updating, there is a negative cycle
            has_negative_cycle = any(dist[u] + w < dist[v] for u, v, w in edges)

        if not has_negative_cycle:
            possible_L.append(L)

    return [min(possible_L), max(possible_L)]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    sets = []

    for _ in range(m):
        sets.append(list(map(int, input().rstrip().split())))

    result = liars(n, sets)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
