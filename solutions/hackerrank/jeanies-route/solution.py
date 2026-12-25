#!/bin/python3

import os
import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

def jeanisRoute(k_cities, roads):
    # If there are fewer than 2 cities to visit, no travel is needed
    if len(city) <= 1:
        return 0

    n = len(roads) + 1
    adj = [[] for _ in range(n + 1)]
    for u, v, w in roads:
        adj[u].append((v, w))
        adj[v].append((u, w))

    has_letter = [False] * (n + 1)
    for c in city:
        has_letter[c] = True

    # First DFS: prune subtrees that contain no letters
    # and compute total weight of edges that must be traversed (each edge traversed twice)
    total_weight = 0
    subtree_has_letter = [False] * (n + 1)

    def dfs1(u, p):
        nonlocal total_weight
        any_letter = has_letter[u]
        for v, w in adj[u]:
            if v != p:
                if dfs1(v, u):
                    any_letter = True
                    total_weight += 2 * w
        subtree_has_letter[u] = any_letter
        return any_letter

    # Start DFS from any city that has a letter
    start_node = city[0]
    dfs1(start_node, 0)

    # Second DFS: find the longest path in the pruned tree using letters as endpoints
    # This represents the path we don't have to return back from.
    max_dist = 0

    def dfs2(u, p):
        nonlocal max_dist
        # Returns the max distance from u down to a letter in its subtree
        d1 = 0  # max
        d2 = 0  # second max

        for v, w in adj[u]:
            if v != p and subtree_has_letter[v]:
                d = dfs2(v, u) + w
                if d > d1:
                    d2 = d1
                    d1 = d
                elif d > d2:
                    d2 = d

        if has_letter[u]:
            max_dist = max(max_dist, d1)

        max_dist = max(max_dist, d1 + d2)

        return d1 if has_letter[u] else (d1 if d1 > 0 else 0)

    dfs2(start_node, 0)

    return total_weight - max_dist

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    nk = input().split()

    n = int(nk[0])

    k = int(nk[1])

    city = list(map(int, input().rstrip().split()))

    roads = []

    for _ in range(n-1):
        roads.append(list(map(int, input().rstrip().split())))

    result = jeanisRoute(k, roads)

    fptr.write(str(result) + '\n')

    fptr.close()
